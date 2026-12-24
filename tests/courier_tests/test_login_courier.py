# tests/courier_tests/test_login_courier.py
import pytest
from utils.payloads import (
    LOGIN_SUCCESS_TEMPLATE,
    LOGIN_MISSING_LOGIN_TEMPLATE,
    LOGIN_MISSING_PASSWORD_TEMPLATE,
    LOGIN_EMPTY_TEMPLATE,
    LOGIN_WRONG_PASSWORD_TEMPLATE,
    LOGIN_NON_EXISTENT_USER_TEMPLATE
)

class TestLoginCourier:
    def test_login_success(self, registered_courier, api):
        """Требование: курьер может авторизоваться. Успешный запрос возвращает id."""
        login_payload = LOGIN_SUCCESS_TEMPLATE.copy()
        login_payload["login"] = registered_courier["login"]
        login_payload["password"] = registered_courier["password"]

        response = api.login_courier(login_payload)
        assert response.status_code == 200, f"Ожидался статус 200, но получен {response.status_code}"

        json_data = response.json()
        assert "id" in json_data, "В ответе отсутствует поле 'id'"
        assert isinstance(json_data["id"], int), "Поле 'id' должно быть числом"


    def test_login_missing_login(self, api, registered_courier):
        """Требование: ошибка, если отсутствует login"""
        payload = LOGIN_MISSING_LOGIN_TEMPLATE.copy()
        payload["password"] = registered_courier["password"]

        response = api.login_courier(payload)
        assert response.status_code == 400, f"Ожидался статус 400, но получен {response.status_code}"
        assert "Недостаточно данных для входа" in response.json().get("message", ""), "Сообщение об ошибке не соответствует ожидаемому"

    def test_login_missing_password(self, api, registered_courier):
        """Требование: ошибка, если отсутствует password"""
        payload = LOGIN_MISSING_PASSWORD_TEMPLATE.copy()
        payload["login"] = registered_courier["login"]

        response = api.login_courier(payload)
        assert response.status_code == 400, f"Ожидался статус 400, но получен {response.status_code}"
        assert "Недостаточно данных для входа" in response.json().get("message", ""), "Сообщение об ошибке не соответствует ожидаемому"

    def test_login_empty_payload(self, api):
        """Требование: ошибка, если payload пустой"""
        response = api.login_courier(LOGIN_EMPTY_TEMPLATE)
        assert response.status_code == 400, f"Ожидался статус 400, но получен {response.status_code}"
        assert "Недостаточно данных для входа" in response.json().get("message", ""), "Сообщение об ошибке не соответствует ожидаемому"

    def test_login_wrong_password(self, api, registered_courier):
        """Требование: ошибка при неверном пароле"""
        payload = LOGIN_WRONG_PASSWORD_TEMPLATE.copy()
        payload["login"] = registered_courier["login"]

        response = api.login_courier(payload)
        assert response.status_code == 404, f"Ожидался статус 404, но получен {response.status_code}"
        assert "Учетная запись не найдена" in response.json().get("message", ""), "Сообщение об ошибке не соответствует ожидаемому"

    def test_login_non_existent_user(self, api):
        """Требование: ошибка при несуществующем пользователе"""
        response = api.login_courier(LOGIN_NON_EXISTENT_USER_TEMPLATE)
        assert response.status_code == 404, f"Ожидался статус 404, но получен {response.status_code}"
        assert "Учетная запись не найдена" in response.json().get("message", ""), "Сообщение об ошибке не соответствует ожидаемому"

        