from collections.abc import Generator

import pytest

from clients.builder import get_http_client
from clients.advertisements_client import AdvertisementsClient
from managers.advertisements_manager import AdvertisementsManager
from models.advertisements import AdvertisementCreateResponse


@pytest.fixture()
def adv_manager(auth_token: str) -> AdvertisementsManager:
    """Менеджер объявлений с авторизацией."""
    client = AdvertisementsClient(get_http_client(token=auth_token))
    return AdvertisementsManager(client)


@pytest.fixture()
def created_advertisement(adv_manager: AdvertisementsManager) -> Generator[AdvertisementCreateResponse]:
    """Создаёт объявление, после теста — удаляет."""
    adv = adv_manager.create_advertisement()
    yield adv
    adv_manager.delete_advertisement(adv.id)


@pytest.fixture()
def adv_client_unauthorized() -> AdvertisementsClient:
    """Клиент без токена — для негативных тестов."""
    return AdvertisementsClient(get_http_client())