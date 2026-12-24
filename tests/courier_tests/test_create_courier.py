# tests/courier_tests/test_create_courier.py
import pytest
import pytest
from utils.payloads import (
    generate_unique_login,
    CREATE_COURIER_TEMPLATE
)

class TestCreateCourier:
    def test_create_success(self, api):
        """Проверка: курьера можно создать"""
        login = generate_unique_login()
        payload = CREATE_COURIER_TEMPLATE.copy()
        payload["login"] = login

        response = api.create_courier(payload)
        assert response.status_code == 201, f"Ожидался 201, но получен {response.status_code}"
        assert response.json() == {"ok": True}, f"Ожидался {{'ok': True}}, но получен {response.json()}"

    def test_create_identical_courier(self, registered_courier, api):
        """Проверка: нельзя создать двух курьеров с одинаковым логином"""
        existing_login = registered_courier["login"]

        payload_duplicate = CREATE_COURIER_TEMPLATE.copy()
        payload_duplicate["login"] = existing_login

        response = api.create_courier(payload_duplicate)

        assert response.status_code == 409, f"Ожидался 409, но получен {response.status_code}"
        assert "message" in response.json()
        assert "уже используется" in response.json()["message"].lower()

    def test_create_duplicate_login(self, registered_courier, api):
        """Проверка: нельзя создать курьера с логином, который уже используется"""
        existing_login = registered_courier["login"]

        payload = CREATE_COURIER_TEMPLATE.copy()
        payload["login"] = existing_login
        payload["password"] = "another_password"
        payload["firstName"] = "Another Name"

        response = api.create_courier(payload)

        assert response.status_code == 409
        assert "message" in response.json()
        assert "уже используется" in response.json()["message"].lower()

    def test_missing_login_field(self, api):
        """Проверка: если нет поля login, запрос возвращает ошибку"""
        payload = CREATE_COURIER_TEMPLATE.copy()
        del payload["login"]
        response = api.create_courier(payload)
        assert response.status_code == 400
        assert "message" in response.json()

    def test_missing_password_field(self, api):
        """Проверка: если нет поля password, запрос возвращает ошибку"""
        payload = CREATE_COURIER_TEMPLATE.copy()
        del payload["password"]
        response = api.create_courier(payload)
        assert response.status_code == 400
        assert "message" in response.json()

    def test_missing_first_name_field(self, api):
        """Проверка: если нет поля firstName, запрос возвращает ошибку"""
        payload = CREATE_COURIER_TEMPLATE.copy()
        del payload["firstName"]
        response = api.create_courier(payload)
        assert response.status_code == 400
        assert "message" in response.json()

    def test_empty_payload(self, api):
        """Проверка: если payload пустой, запрос возвращает ошибку"""
        response = api.create_courier({})
        assert response.status_code == 400
        assert "message" in response.json()

