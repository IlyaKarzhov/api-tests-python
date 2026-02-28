import allure
import requests
from requests import Response


class HTTPClient:
    def __init__(self, base_url: str, headers: dict = None):
        self.session = requests.Session()
        self.base_url = base_url
        self.session.headers.update(headers or {})

    @allure.step("GET {path}")
    def get(self, path: str, **kwargs) -> Response:
        return self.session.get(f"{self.base_url}{path}", **kwargs)

    @allure.step("POST {path}")
    def post(self, path: str, **kwargs) -> Response:
        return self.session.post(f"{self.base_url}{path}", **kwargs)

    @allure.step("PUT {path}")
    def put(self, path: str, **kwargs) -> Response:
        return self.session.put(f"{self.base_url}{path}", **kwargs)

    @allure.step("PATCH {path}")
    def patch(self, path: str, **kwargs) -> Response:
        return self.session.patch(f"{self.base_url}{path}", **kwargs)

    @allure.step("DELETE {path}")
    def delete(self, path: str, **kwargs) -> Response:
        return self.session.delete(f"{self.base_url}{path}", **kwargs)
