from requests import Response
from models.advertisements import (
    AdvertisementCreateResponse,
    AdvertisementResponse,
    CreateAdvertisementRequest,
    UpdateAdvertisementRequest,
)


def assert_create_success(response: Response, request: CreateAdvertisementRequest) -> AdvertisementCreateResponse:
    """Проверяет успешное создание объявления: статус 201, поля совпадают с запросом."""
    assert response.status_code == 201, f"Expected 201, got {response.status_code}: {response.text}"
    adv = AdvertisementCreateResponse.model_validate(response.json())
    assert adv.title == request.title
    assert adv.description == request.description
    if request.price is not None:
        assert adv.price == request.price
    if request.quantity is not None:
        assert adv.quantity == request.quantity
    assert adv.id, "Advertisement ID is empty"
    return adv


def assert_get_success(response: Response, expected_id: str) -> AdvertisementResponse:
    """Проверяет успешное получение объявления по ID."""
    assert response.status_code == 200, f"Expected 200, got {response.status_code}: {response.text}"
    adv = AdvertisementResponse.model_validate(response.json())
    assert adv.id == expected_id
    return adv


def assert_update_success(
    response: Response,
    advertisement_id: str,
    payload: UpdateAdvertisementRequest,
    original: AdvertisementResponse,
) -> AdvertisementResponse:
    """Проверяет успешное обновление: изменённые поля обновились, остальные не тронуты."""
    assert response.status_code == 200, f"Expected 200, got {response.status_code}: {response.text}"
    updated = AdvertisementResponse.model_validate(response.json())
    assert updated.id == advertisement_id

    assert updated.title == (payload.title if payload.title is not None else original.title)
    assert updated.description == (payload.description if payload.description is not None else original.description)
    assert updated.price == (payload.price if payload.price is not None else original.price)
    assert updated.quantity == (payload.quantity if payload.quantity is not None else original.quantity)

    return updated


def assert_delete_success(response: Response):
    """Проверяет успешное удаление объявления: статус 200 или 204."""
    assert response.status_code in (200, 204), (
        f"Expected 200/204, got {response.status_code}: {response.text}"
    )


def assert_not_found(response: Response):
    """404 — ресурс не найден, 400 — невалидный формат ID."""
    assert response.status_code in (400, 404), (
        f"Expected 400/404, got {response.status_code}: {response.text}"
    )


def assert_unauthorized(response: Response):
    """Проверяет отказ в доступе без авторизации: статус 401."""
    assert response.status_code == 401, f"Expected 401, got {response.status_code}: {response.text}"
