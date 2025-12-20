import requests
from .ip_provider import IPProvider

class JsonIpProvider(IPProvider):
    def get_ip(self) -> str:
        url = "https://jsonip.com/"
        res = requests.get(url, timeout=5).json()
        return res.get("ip", "unknown")
