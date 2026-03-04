import allure
import pytest

from managers.advertisements_manager import AdvertisementsManager
from models.advertisements import (
    AdvertisementCreateResponse,
    CreateAdvertisementRequest,
    UpdateAdvertisementRequest,
)
from utils.assertions.advertisements import (
    assert_create_success,
    assert_not_found,
    assert_update_success,
)
from utils.fakers import random_advertisement_request


@allure.feature("Advertisements")
@allure.story("Create")
class TestCreateAdvertisement:

    @allure.title("Create advertisement with valid data")
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.description("Создаём объявление с полными данными, проверяем что поля совпадают с запросом.")
    def test_create_advertisement(self, adv_manager: AdvertisementsManager):
        payload = random_advertisement_request()
        adv = adv_manager.create_advertisement(payload=payload)
        assert adv.title == payload.title
        assert adv.description == payload.description
        assert adv.id
        adv_manager.delete_advertisement(adv.id)

    @allure.title("Create advertisement with required fields only")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.description("Создаём объявление без price и quantity — опциональные поля.")
    def test_create_advertisement_minimal(self, adv_manager: AdvertisementsManager):
        payload = CreateAdvertisementRequest(
            title="Minimal ad",
            description="No price, no quantity",
        )
        adv = adv_manager.create_advertisement(payload=payload)
        assert adv.title == payload.title
        adv_manager.delete_advertisement(adv.id)


@allure.feature("Advertisements")
@allure.story("Read")
class TestGetAdvertisement:

    @allure.title("Get existing advertisement by id")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_get_advertisement(
        self,
        adv_manager: AdvertisementsManager,
        created_advertisement: AdvertisementCreateResponse,
    ):
        adv = adv_manager.get_advertisement(created_advertisement.id)
        assert adv.id == created_advertisement.id
        assert adv.title == created_advertisement.title

    @allure.title("Get advertisement with invalid ID returns 400")
    @allure.severity(allure.severity_level.NORMAL)
    def test_get_advertisement_invalid_id(self, adv_manager: AdvertisementsManager):
        response = adv_manager.client.get_advertisement_api("non-existent-id-12345")
        assert response.status_code == 400


@allure.feature("Advertisements")
@allure.story("Update")
class TestUpdateAdvertisement:

    @allure.title("Partial update — only title changes, other fields unchanged")
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.description("PUT с одним изменённым полем. Остальные поля должны остаться прежними.")
    def test_update_title_only(
        self,
        adv_manager: AdvertisementsManager,
        created_advertisement: AdvertisementCreateResponse,
    ):
        original = adv_manager.get_advertisement(created_advertisement.id)
        payload = UpdateAdvertisementRequest(
            title="Updated Title",
            description=original.description,
            price=original.price,
            quantity=original.quantity,
        )
        response = adv_manager.client.update_advertisement_api(created_advertisement.id, payload)
        assert_update_success(response, created_advertisement.id, payload, original)

    @allure.title("Full update of advertisement")
    @allure.severity(allure.severity_level.NORMAL)
    def test_full_update(
        self,
        adv_manager: AdvertisementsManager,
        created_advertisement: AdvertisementCreateResponse,
    ):
        original = adv_manager.get_advertisement(created_advertisement.id)
        payload = UpdateAdvertisementRequest(
            title="New Title",
            description="New Description",
            price=999.99,
            quantity=42,
        )
        response = adv_manager.client.update_advertisement_api(created_advertisement.id, payload)
        assert_update_success(response, created_advertisement.id, payload, original)


@allure.feature("Advertisements")
@allure.story("Delete")
class TestDeleteAdvertisement:

    @allure.title("Delete advertisement — verify it is no longer accessible")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_delete_advertisement(self, adv_manager: AdvertisementsManager):
        adv = adv_manager.create_advertisement()
        adv_manager.delete_advertisement(adv.id)

        response = adv_manager.client.get_advertisement_api(adv.id)
        assert_not_found(response)


@allure.feature("Advertisements")
@allure.story("List")
class TestGetAdvertisementsList:

    @allure.title("Advertisements list returns items")
    @allure.severity(allure.severity_level.NORMAL)
    def test_get_advertisements_list(
        self,
        adv_manager: AdvertisementsManager,
        created_advertisement: AdvertisementCreateResponse,
    ):
        result = adv_manager.get_advertisements()
        assert result.total > 0
        assert len(result.items) > 0
