from pydantic import BaseModel


class PhotoResponse(BaseModel):
    id: str
    url: str
    sort_order: int
    created_at: str


class PhotoReorderRequest(BaseModel):
    id: str
    sort_order: int
