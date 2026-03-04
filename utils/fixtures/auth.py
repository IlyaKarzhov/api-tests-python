import pytest

from clients.builder import get_http_client
from clients.auth_client import AuthClient
from managers.auth_manager import AuthManager
from models.auth import AuthResponse
from utils.fakers import random_register_request, default_login_request


@pytest.fixture(scope="session")
def auth_token() -> str:
    """Логинит тестового пользователя и возвращает токен на всю сессию."""
    client = AuthClient(get_http_client())
    manager = AuthManager(client)
    auth = manager.login_user()
    return auth.token


@pytest.fixture()
def registered_user() -> AuthResponse:
    """Регистрирует нового пользователя и возвращает AuthResponse."""
    client = AuthClient(get_http_client())
    manager = AuthManager(client)
    return manager.register_user()


@pytest.fixture()
def auth_manager() -> AuthManager:
    """AuthManager без токена (для register/login тестов)."""
    return AuthManager(AuthClient(get_http_client()))


@pytest.fixture()
def authenticated_auth_manager(auth_token: str) -> AuthManager:
    """AuthManager с токеном (для logout и т.д.)."""
    return AuthManager(AuthClient(get_http_client(token=auth_token)))