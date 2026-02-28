from pathlib import Path

from clients.advertisements_client import AdvertisementsClient
from models.advertisements import (
    AdvertisementCreateResponse,
    AdvertisementListResponse,
    AdvertisementResponse,
    CreateAdvertisementRequest,
    UpdateAdvertisementRequest,
)
from utils.fakers import random_advertisement_request
from utils.file_helper import get_test_photo_path


class AdvertisementsManager:
    def __init__(self, client: AdvertisementsClient):
        self.client = client

    def create_advertisement(
        self,
        payload: CreateAdvertisementRequest | None = None,
        photo_path: Path | None = None
    ) -> AdvertisementCreateResponse:
        if not payload:
            payload = random_advertisement_request()
        if not photo_path:
            photo_path = get_test_photo_path()
        response = self.client.create_advertisement_api(payload, photo_path)
        return AdvertisementCreateResponse.model_validate(response.json())

    def get_advertisement(self, advertisement_id: str) -> AdvertisementResponse:
        response = self.client.get_advertisement_api(advertisement_id)
        return AdvertisementResponse.model_validate(response.json())

    def get_advertisements(self, **params) -> AdvertisementListResponse: 
        response = self.client.get_advertisements_api(**params)
        return AdvertisementListResponse.model_validate(response.json())

    def update_advertisement(
        self,
        advertisement_id: str,
        payload: UpdateAdvertisementRequest | None = None
    ) -> AdvertisementResponse:
        if not payload:
            payload = UpdateAdvertisementRequest()
        response = self.client.update_advertisement_api(advertisement_id, payload)
        return AdvertisementResponse.model_validate(response.json())

    def delete_advertisement(self, advertisement_id: str) -> None:
        self.client.delete_advertisement_api(advertisement_id)

    def get_my_advertisements(self, **params) -> AdvertisementListResponse:
        response = self.client.get_my_advertisements_api(**params)
        return AdvertisementListResponse.model_validate(response.json())
