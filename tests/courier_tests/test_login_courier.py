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
    def test_login_success(self, created_courier, api):
        """Требование: курьер может авторизоваться. Успешный запрос возвращает id."""
        login_payload = LOGIN_SUCCESS_TEMPLATE.copy()
        login_payload["login"] = created_courier["login"]
        login_payload["password"] = created_courier["password"]

        response = api.login_courier(login_payload)
        assert response.status_code == 200
        assert "id" in response.json()
        assert isinstance(response.json()["id"], int)
        assert response.json()["id"] == created_courier["id"]

    def test_login_missing_fields(self, api, created_courier):
        """Требование: для авторизации нужны все обязательные поля."""
        # Нет login
        payload_no_login = LOGIN_MISSING_LOGIN_TEMPLATE.copy()
        payload_no_login["password"] = created_courier["password"]
        resp = api.login_courier(payload_no_login)
        assert resp.status_code == 400
        expected_response = {"code": 400, "message": "Недостаточно данных для входа"}
        assert resp.json() == expected_response

        # Нет password
        payload_no_password = LOGIN_MISSING_PASSWORD_TEMPLATE.copy()
        payload_no_password["login"] = created_courier["login"]
        resp = api.login_courier(payload_no_password)
        assert resp.status_code == 400
        assert resp.json() == expected_response

        # Пустой payload
        resp = api.login_courier(LOGIN_EMPTY_TEMPLATE)
        assert resp.status_code == 400
        assert resp.json() == expected_response

    def test_login_with_wrong_password(self, api, created_courier):
        """Требование: система вернёт ошибку при неверном пароле."""
        wrong_pass_payload = LOGIN_WRONG_PASSWORD_TEMPLATE.copy()
        wrong_pass_payload["login"] = created_courier["login"]
        resp = api.login_courier(wrong_pass_payload)
        assert resp.status_code == 404
        actual_message = resp.json()["message"]
        expected_phrase = "Учетная запись не найдена"
        assert expected_phrase in actual_message

    def test_login_with_non_existent_user(self, api):
        """Требование: ошибка при авторизации под несуществующим пользователем."""
        non_existent_payload = LOGIN_NON_EXISTENT_USER_TEMPLATE.copy()
        resp = api.login_courier(non_existent_payload)
        assert resp.status_code == 404
        actual_message = resp.json()["message"]
        expected_phrase = "Учетная запись не найдена"
        assert expected_phrase in actual_message

        
        