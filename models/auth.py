from pydantic import BaseModel

from settings import base_settings


class RegisterRequest(BaseModel):
    email: str
    password: str
    first_name: str
    last_name: str | None = None


class LoginRequest(BaseModel):
    email: str = base_settings.test_user.email
    password: str = base_settings.test_user.password


class UserResponse(BaseModel):
    id: str
    email: str
    first_name: str
    last_name: str | None = None
    birth_date: str | None = None
    created_at: str
    updated_at: str


class AuthResponse(BaseModel):
    token: str
    user: UserResponse
