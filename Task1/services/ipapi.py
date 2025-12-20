import requests
from .ip_provider import IPProvider

class IpApiProvider(IPProvider):
    def get_ip(self) -> str:
        url = "http://ip-api.com/json/"
        res = requests.get(url, timeout=5).json()
        return res.get("query", "unknown")
