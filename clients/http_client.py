import allure
import requests
from requests import Response


class APIError(Exception):
    """Кастомное исключение для неуспешных ответов API."""
    def __init__(self, response: Response):
        self.response = response
        self.status_code = response.status_code
        self.url = response.url
        self.method = response.request.method
        self.body = response.text[:500]

    def __str__(self):
        return (
            f"\n{'=' * 60}\n"
            f"  API ERROR\n"
            f"{'=' * 60}\n"
            f"  {self.method} {self.url}\n"
            f"  Status: {self.status_code}\n"
            f"  Body:   {self.body}\n"
            f"{'=' * 60}"
        )


class HTTPClient:
    def __init__(self, base_url: str, headers: dict = {}):
        self.session = requests.Session()
        self.base_url = base_url
        self.session.headers.update(headers or {})

    def _attach_response(self, response: Response):
        """Аттачит детали запроса и ответа в Allure-отчёт."""
        allure.attach(
            f"{response.request.method} {response.url}\n"
            f"Status: {response.status_code}\n"
            f"Body: {response.text[:1000]}",
            name=f"{response.request.method} {response.status_code}",
            attachment_type=allure.attachment_type.TEXT
        )

    @allure.step("GET {path}")
    def get(self, path: str, **kwargs) -> Response:
        response = self.session.get(f"{self.base_url}{path}", **kwargs)
        self._attach_response(response)
        return response

    @allure.step("POST {path}")
    def post(self, path: str, **kwargs) -> Response:
        response = self.session.post(f"{self.base_url}{path}", **kwargs)
        self._attach_response(response)
        return response

    @allure.step("PUT {path}")
    def put(self, path: str, **kwargs) -> Response:
        response = self.session.put(f"{self.base_url}{path}", **kwargs)
        self._attach_response(response)
        return response

    @allure.step("PATCH {path}")
    def patch(self, path: str, **kwargs) -> Response:
        response = self.session.patch(f"{self.base_url}{path}", **kwargs)
        self._attach_response(response)
        return response

    @allure.step("DELETE {path}")
    def delete(self, path: str, **kwargs) -> Response:
        response = self.session.delete(f"{self.base_url}{path}", **kwargs)
        self._attach_response(response)
        return response
