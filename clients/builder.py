from clients.http_client import HTTPClient
from settings import base_settings


def get_http_client(token: str = None) -> HTTPClient:
    headers = {
        "User-Agent": "TestClient/1.0",
    }

    if token:
        headers["Authorization"] = f"Bearer {token}"

    return HTTPClient(
        base_url=base_settings.base_url,
        headers=headers
    )