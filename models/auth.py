from pydantic import BaseModel


class RegisterRequest(BaseModel):
    email: str
    password: str
    first_name: str
    last_name: str | None = None


class LoginRequest(BaseModel):
    email: str
    password: str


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
