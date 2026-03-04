from pathlib import Path

from clients.photos_client import PhotosClient
from models.photos import PhotoResponse, PhotoReorderRequest
from utils.file_helper import get_test_photo_path


class PhotosManager:
    def __init__(self, client: PhotosClient):
        self.client = client

    def get_photos(self, advertisement_id: str) -> list[PhotoResponse]:
        """Возвращает список фото объявления."""
        response = self.client.get_photos_api(advertisement_id)
        return [PhotoResponse.model_validate(p) for p in response.json()]

    def upload_photo(
        self,
        advertisement_id: str,
        photo_path: Path | None = None,
        sort_order: int | None = None,
    ) -> PhotoResponse:
        """Загружает фото к объявлению. Если путь не указан — использует дефолтный тестовый файл."""
        if not photo_path:
            photo_path = get_test_photo_path()
        response = self.client.upload_photo_api(advertisement_id, photo_path, sort_order)
        return PhotoResponse.model_validate(response.json())

    def reorder_photos(
        self,
        advertisement_id: str,
        payload: list[PhotoReorderRequest],
    ) -> None:
        """Переставляет порядок фото. API возвращает SuccessResponse, не список фото."""
        self.client.reorder_photos_api(advertisement_id, payload)

    def delete_photo(self, advertisement_id: str, photo_id: str) -> None:
        """Удаляет конкретное фото из объявления."""
        self.client.delete_photo_api(advertisement_id, photo_id)
