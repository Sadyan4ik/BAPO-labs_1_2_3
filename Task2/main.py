import os
from pathlib import Path
from fastapi import FastAPI
from fastapi.responses import HTMLResponse, JSONResponse, Response
import uvicorn

from services.ipapi import IpApiProvider
from services.jsonip import JsonIpProvider
from services.ip_provider import IPProvider

from services.state import get_type, set_type
from prometheus_client import Counter, Histogram, generate_latest
import time

app = FastAPI()

DATA_DIR = Path(os.getenv("DATA_DIR", "/app/data"))
DATA_DIR.mkdir(parents=True, exist_ok=True)
TYPE_FILE = DATA_DIR / "type.txt"

API_TYPE = os.getenv("TYPE", "jsonip")

PROVIDERS: dict[str, IPProvider] = {
    "ipapi": IpApiProvider(),
    "jsonip": JsonIpProvider(),
}

REQUEST_COUNT = Counter(
    "http_requests_total",
    "Total HTTP requests",
    ["method", "endpoint"]
)

REQUEST_LATENCY = Histogram(
    "http_request_duration_seconds",
    "HTTP request latency",
    ["endpoint"]
)

@app.middleware("http")
async def metrics_middleware(request, call_next):
    start = time.time()
    response = await call_next(request)
    REQUEST_COUNT.labels(request.method, request.url.path).inc()
    REQUEST_LATENCY.labels(request.url.path).observe(time.time() - start)
    return response

@app.get("/metrics")
def metrics():
    return Response(generate_latest(), media_type="text/plain")

@app.get("/favicon.ico")
def favicon():
    return Response(status_code=204)

@app.post("/set_type/{new_type}")
def set_type_handler(new_type: str):
    if new_type in PROVIDERS:
        set_type(new_type)
        return {"status": "ok", "type": new_type}
    return {"status": "error"}


@app.get("/json")
def get_ip_json():
    """Получить IP в формате JSON"""
    provider = PROVIDERS[get_type(API_TYPE)]
    ip = provider.get_ip()
    return JSONResponse(content={"myIP": ip})

@app.get("/", response_class=HTMLResponse)
def read_ip():
    provider = PROVIDERS[get_type(API_TYPE)]
    ip = provider.get_ip()
    html = f"""
    <html>
    <head>
        <title>My IP</title>
        <style>
            body {{
                font-family: Arial, sans-serif;
                background: #f3f3f3;
                display: flex;
                justify-content: center;
                align-items: center;
                height: 100vh;
            }}
            .card {{
                background: white;
                padding: 20px 40px;
                border-radius: 12px;
                box-shadow: 0 4px 12px rgba(0,0,0,0.1);
                text-align: center;
            }}
            .ip {{
                font-size: 30px;
                margin-top: 10px;
                font-weight: bold;
                color: #333;
            }}
            .btn {{
                margin-top: 15px;
                padding: 10px 20px;
                border-radius: 8px;
                border: none;
                font-size: 16px;
                cursor: pointer;
                background: #00b7ff;
                color: white;
            }}
            .btn:hover {{
                background: #6ed6ff;
            }}
            .btn2 {{
                background: #3d2bff;
            }}
            .btn2:hover {{
                background: #a299ff;
            }}
            .json-link {{
                display: inline-block;
                margin-top: 15px;
                padding: 10px 20px;
                background: #28a745;
                color: white;
                text-decoration: none;
                border-radius: 8px;
                font-size: 16px;
            }}
            .json-link:hover {{
                background: #218838;
            }}
            .grafana-link {{
                display: inline-block;
                margin-top: 15px;
                padding: 10px 20px;
                background: #f05a28;
                color: white;
                text-decoration: none;
                border-radius: 8px;
                font-size: 16px;
            }}

            .grafana-link:hover {{
                background: #ff7b4a;
            }}
        </style>
        <script>
            function changeType(type) {{
                fetch('/set_type/' + type, {{
                    method: 'POST'
                }}).then(r => r.json()).then(data => {{
                    if (data.status === 'ok') {{
                        location.reload();
                    }}
                }});
            }}
        </script>
    </head>
    <body>
        <div class="card">
            <h2>Your IP address</h2>
            <div class="ip">&#123;"myIP": "{ip}"&#125;</div>
            
            <a href="/json" class="json-link" target="_blank">
                Получить json-файл с IP
            </a>
            <a href="http://localhost:3000" target="_blank" class="grafana-link">
                Открыть Grafana
            </a>
            <p style="margin-top: 20px;">Текущий TYPE: <b>{API_TYPE}</b></p>
            
            <div>
                <button class="btn" onclick="changeType('ipapi')">Включить ipapi</button>
                <button class="btn btn2" onclick="changeType('jsonip')">Включить jsonip</button>
            </div>
        </div>
    </body>
    </html>
    """
    return HTMLResponse(content=html)

if __name__ == '__main__':
    uvicorn.run("main:app", host="0.0.0.0", port=8000)
