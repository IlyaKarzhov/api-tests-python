from pydantic import BaseModel, Field
from utils.fakers import random_string, random_float, random_int


class UpdateAdvertisementRequest(BaseModel):
    title: str | None = Field(default_factory=random_string)
    description: str | None = Field(default_factory=random_string)
    price: float | None = Field(default_factory=random_float)
    quantity: int | None = Field(default_factory=random_int)


class AdvertisementCreateResponse(BaseModel):
    id: str
    title: str
    description: str
    price: float | None = None
    quantity: int | None = None
    user_id: str
    created_at: str
    updated_at: str


class AdvertisementResponse(BaseModel):
    id: str
    title: str
    description: str
    price: float | None = None
    quantity: int | None = None
    user_id: str
    user: dict | None = None
    created_at: str
    updated_at: str


class AdvertisementListResponse(BaseModel):
    items: list[AdvertisementResponse]
    total: int
    has_next: bool
    next_cursor: str | None = None
