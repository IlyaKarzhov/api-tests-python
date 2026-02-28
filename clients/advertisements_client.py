import allure
import mimetypes
from pathlib import Path
from requests import Response

from clients.http_client import HTTPClient
from models.advertisements import CreateAdvertisementRequest, UpdateAdvertisementRequest
from utils.constants.routes import APIRoutes


class AdvertisementsClient:
    def __init__(self, client: HTTPClient):
        self.client = client

    #!!! Обязательно к этому вернуться, нужно проверть модель реквеста/респонса и swagger насчет этого endpoint'а
    @allure.step("Get advertisements list")
    def get_advertisements_api(self, **params) -> Response:
        return self.client.get(APIRoutes.ADVERTISEMENTS, params=params)

    @allure.step("Get advertisement {advertisement_id}")
    def get_advertisement_api(self, advertisement_id: str) -> Response:
        return self.client.get(APIRoutes.ADVERTISEMENT, params={"id": advertisement_id})

    @allure.step("Create advertisement")
    def create_advertisement_api(
        self,
        payload: CreateAdvertisementRequest | dict,
        photo_path: Path | None = None
    ) -> Response:
        data = payload.model_dump(exclude_none=True) if isinstance(payload, CreateAdvertisementRequest) else payload

        if photo_path is None:
            return self.client.post(APIRoutes.ADVERTISEMENT, data=data)

        mime_type, _ = mimetypes.guess_type(photo_path)
        with open(photo_path, "rb") as photo:
            files = [("photos", (photo_path.name, photo, mime_type))]
            return self.client.post(APIRoutes.ADVERTISEMENT, data=data, files=files)


    #!!! Здесь нужно перед PUT обязательно получать поля через GET, чтобы дальше сверить изменили ли мы то, что хотели и не затронули лишнего. (в сваггере стоит PUT — думал реализовать через PATCH...)
    @allure.step("Update advertisement {advertisement_id}")
    def update_advertisement_api(
        self,
        advertisement_id: str,
        payload: UpdateAdvertisementRequest | dict
    ) -> Response:
        data = payload.model_dump(exclude_none=True) if isinstance(payload, UpdateAdvertisementRequest) else payload
        return self.client.put(
            APIRoutes.ADVERTISEMENT,
            params={"id": advertisement_id},
            json=data
        )

    @allure.step("Delete advertisement {advertisement_id}")
    def delete_advertisement_api(self, advertisement_id: str) -> Response:
        return self.client.delete(APIRoutes.ADVERTISEMENT, params={"id": advertisement_id})

    @allure.step("Get my advertisements")
    def get_my_advertisements_api(self, **params) -> Response:
        return self.client.get(APIRoutes.MY_ADVERTISEMENTS, params=params)
