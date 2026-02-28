from clients.auth_client import AuthClient
from models.auth import AuthResponse, RegisterRequest, LoginRequest
from utils.fakers import random_register_request, default_login_request


class AuthManager:
    def __init__(self, client: AuthClient):
        self.client = client

    def register_user(self, payload: RegisterRequest | None = None) -> AuthResponse:
        if not payload:
            payload = random_register_request()
        response = self.client.register_api(payload)
        return AuthResponse.model_validate(response.json())

    def login_user(self, payload: LoginRequest | None = None) -> AuthResponse:
        if not payload:
            payload = default_login_request()
        response = self.client.login_api(payload)
        return AuthResponse.model_validate(response.json())

    def logout_user(self) -> None:
        self.client.logout_api()
