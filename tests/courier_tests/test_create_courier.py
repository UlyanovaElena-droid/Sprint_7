# tests/courier_tests/test_create_courier.py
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

    def test_create_identical_courier(self, api):
        """Проверка: нельзя создать двух полностью идентичных курьеров"""
        login = generate_unique_login()
        payload_first = CREATE_COURIER_TEMPLATE.copy()
        payload_first["login"] = login

        response_first = api.create_courier(payload_first)
        assert response_first.status_code == 201

        payload_second = CREATE_COURIER_TEMPLATE.copy()
        payload_second["login"] = login
        payload_second["password"] = payload_first["password"]
        payload_second["firstName"] = payload_first["firstName"]

        response_second = api.create_courier(payload_second)
        assert response_second.status_code == 409, f"Ожидался 409, но получен {response_second.status_code}"
        assert "message" in response_second.json()
        assert "уже используется" in response_second.json()["message"].lower()

    def test_create_duplicate_login(self, api):
        """Проверка: нельзя создать двух курьеров с одинаковым логином"""
        login = generate_unique_login()

        first_payload = CREATE_COURIER_TEMPLATE.copy()
        first_payload["login"] = login
        response_first = api.create_courier(first_payload)
        assert response_first.status_code == 201

        duplicate_payload = CREATE_COURIER_TEMPLATE.copy()
        duplicate_payload["login"] = login
        duplicate_payload["password"] = "another_password"
        duplicate_payload["firstName"] = "Another Name"

        response_dup = api.create_courier(duplicate_payload)
        assert response_dup.status_code == 409
        assert "message" in response_dup.json()
        assert "уже используется" in response_dup.json()["message"].lower()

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

        

