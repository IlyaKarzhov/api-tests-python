import allure
from requests import Response

from clients.http_client import HTTPClient
from models.auth import LoginRequest, RegisterRequest
from utils.constants.routes import APIRoutes


class AuthClient:
    def __init__(self, client: HTTPClient):
        self.client = client

    @allure.step("Register user")
    def register_api(self, payload: RegisterRequest) -> Response:
        return self.client.post(APIRoutes.AUTH_REGISTER, json=payload.model_dump())

    @allure.step("Login user")
    def login_api(self, payload: LoginRequest) -> Response:
        return self.client.post(APIRoutes.AUTH_LOGIN, json=payload.model_dump())

    @allure.step("Logout user")
    def logout_api(self) -> Response:
        return self.client.post(APIRoutes.AUTH_LOGOUT)
