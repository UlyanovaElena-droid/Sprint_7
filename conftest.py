# conftest.py
import pytest
from api_methods import ApiMethods
from utils.payloads import generate_unique_login, CREATE_COURIER_TEMPLATE


@pytest.fixture
def api():
    return ApiMethods()

@pytest.fixture
def created_courier(api):
    """Фикстура: создаёт курьера перед тестом и возвращает его данные."""

    login = generate_unique_login()
    password = CREATE_COURIER_TEMPLATE["password"]

    payload = CREATE_COURIER_TEMPLATE.copy()
    payload["login"] = login

    response_create = api.create_courier(payload)
    assert response_create.status_code == 201, f"Не удалось создать курьера: {response_create.status_code}"

    login_payload = {
        "login": login,
        "password": password
    }
    response_login = api.login_courier(login_payload)
    assert response_login.status_code == 200, f"Не удалось получить ID курьера: {response_login.status_code}"

    courier_id = response_login.json().get("id")
    assert courier_id is not None, "Не удалось получить ID курьера"

    yield {
        "login": login,
        "password": password,
        "id": courier_id
    } 