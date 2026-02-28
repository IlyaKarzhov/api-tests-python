from pydantic import BaseModel


class CreateAdvertisementRequest(BaseModel):
    title: str
    description: str
    price: float | None = None
    quantity: int | None = None


class UpdateAdvertisementRequest(BaseModel):
    title: str | None = None
    description: str | None = None
    price: float | None = None
    quantity: int | None = None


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
