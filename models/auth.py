from pydantic import BaseModel, Field
from utils.fakers import random_email, random_password, random_string
from settings import base_settings



class RegisterRequest(BaseModel):
    email: str = Field(default_factory=random_email)
    password: str = Field(default_factory=random_password)
    first_name: str = Field(default_factory=random_string)
    last_name: str = Field(default_factory=random_string)


class LoginRequest(BaseModel):
    email: str = Field(default=base_settings.test_user.email)
    password: str = Field(default=base_settings.test_user.password)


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
