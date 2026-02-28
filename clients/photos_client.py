import allure
import mimetypes
from pathlib import Path
from requests import Response

from clients.http_client import HTTPClient
from models.photos import PhotoReorderRequest


class PhotosClient:
    def __init__(self, client: HTTPClient):
        self.client = client

    @allure.step("Get advertisement {advertisement_id} photos")
    def get_photos_api(self, advertisement_id: str) -> Response:
        return self.client.get(f"/advertisements/{advertisement_id}/photos")

    @allure.step("Upload photo to advertisement {advertisement_id}")
    def upload_photo_api(
        self,
        advertisement_id: str,
        photo_path: Path,
        sort_order: int | None = None
    ) -> Response:
        mime_type, _ = mimetypes.guess_type(photo_path)
        data = {} if sort_order is None else {"sort_order": sort_order}
        with open(photo_path, "rb") as photo:
            files = [("file", (photo_path.name, photo, mime_type))]
            return self.client.post(
                f"/advertisements/{advertisement_id}/photos",
                data=data,
                files=files
            )

    @allure.step("Reorder photos in advertisement {advertisement_id}")
    def reorder_photos_api(
        self,
        advertisement_id: str,
        payload: list[PhotoReorderRequest] | list[dict]
    ) -> Response:
        data = [
            p.model_dump() if isinstance(p, PhotoReorderRequest) else p
            for p in payload
        ]
        return self.client.patch(
            f"/advertisements/{advertisement_id}/photos/reorder",
            json=data
        )

    @allure.step("Delete photo {photo_id} from advertisement {advertisement_id}")
    def delete_photo_api(self, advertisement_id: str, photo_id: str) -> Response:
        return self.client.delete(
            f"/advertisements/{advertisement_id}/photos/{photo_id}"
        )
