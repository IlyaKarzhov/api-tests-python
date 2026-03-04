from requests import Response
from models.auth import AuthResponse


def assert_register_success(response: Response) -> AuthResponse:
    """Проверяет успешную регистрацию: статус 201, наличие токена и email."""
    assert response.status_code == 201, f"Expected 201, got {response.status_code}: {response.text}"
    body = response.json()
    assert "token" in body, "Response missing 'token'"
    assert "user" in body, "Response missing 'user'"
    auth = AuthResponse.model_validate(body)
    assert auth.user.email, "User email is empty"
    assert auth.token, "Token is empty"
    return auth


def assert_login_success(response: Response) -> AuthResponse:
    """Проверяет успешный логин: статус 200, наличие токена."""
    assert response.status_code == 200, f"Expected 200, got {response.status_code}: {response.text}"
    auth = AuthResponse.model_validate(response.json())
    assert auth.token, "Token is empty"
    return auth


def assert_auth_error(response: Response, expected_status: int = 401):
    """Проверяет ошибку авторизации с ожидаемым статусом."""
    assert response.status_code == expected_status, (
        f"Expected {expected_status}, got {response.status_code}: {response.text}"
    )


def assert_register_duplicate(response: Response):
    """Проверяет 409 при регистрации дубликата email."""
    assert response.status_code in (400, 409), (
        f"Expected 400/409 for duplicate, got {response.status_code}: {response.text}"
    )
