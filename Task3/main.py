import os
from pathlib import Path
import requests
from fastapi import FastAPI
from fastapi.responses import Response, HTMLResponse, JSONResponse
import uvicorn

app = FastAPI()

DATA_DIR = Path(os.getenv("DATA_DIR", "/app/data"))
DATA_DIR.mkdir(parents=True, exist_ok=True)
TYPE_FILE = DATA_DIR / "type.txt"

DEFAULT_TYPE = os.getenv("TYPE", "jsonip")

def read_type():
    if TYPE_FILE.exists():
        try:
            return TYPE_FILE.read_text().strip()
        except Exception:
            return DEFAULT_TYPE
    return DEFAULT_TYPE

def write_type(value: str):
    try:
        TYPE_FILE.write_text(value)
    except Exception:
        pass

API_TYPE = read_type()

def get_ip_from_ipapi():
    url = "http://ip-api.com/json/"
    res = requests.get(url, timeout=5).json()
    return res.get("query")

def get_ip_from_jsonip():
    url = "https://jsonip.com/"
    res = requests.get(url, timeout=5).json()
    return res.get("ip")

@app.get("/json")
def get_ip_json():
    """Получить IP в формате JSON"""
    if API_TYPE == "jsonip":
        ip = get_ip_from_jsonip()
    else:
        ip = get_ip_from_ipapi()
    
    return JSONResponse(content={"myIP": ip})

@app.get("/favicon.ico")
def favicon():
    return Response(status_code=204)

@app.post("/set_type/{new_type}")
def set_type(new_type: str):
    global API_TYPE
    if new_type not in ["ipapi", "jsonip"]:
        return {"status": "error", "reason": "invalid type"}
    API_TYPE = new_type
    write_type(new_type)
    return {"status": "ok", "type": API_TYPE}

@app.get("/", response_class=HTMLResponse)
def read_ip():
    if API_TYPE == "jsonip":
        ip = get_ip_from_jsonip()
    else:
        ip = get_ip_from_ipapi() # '10.20.30.40'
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
