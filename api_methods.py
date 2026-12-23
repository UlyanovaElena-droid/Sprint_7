# api_methods.py
import requests
from utils.api_endpoints import (
    BASE_URL,
    COURIER_ENDPOINT,
    COURIER_LOGIN_ENDPOINT,
    ORDERS_ENDPOINT
)

class ApiMethods:
    """API-клиент для работы с сервисом Яндекс Самокат."""

    @staticmethod
    def create_courier(payload):
        """Создает нового курьера."""
        url = f"{BASE_URL}{COURIER_ENDPOINT}"
        return requests.post(url, data=payload)

    @staticmethod
    def login_courier(payload):
        """Выполняет авторизацию курьера."""
        url = f"{BASE_URL}{COURIER_LOGIN_ENDPOINT}"
        return requests.post(url, data=payload)

    @staticmethod
    def create_order(payload):
        """Создает новый заказ."""
        url = f"{BASE_URL}{ORDERS_ENDPOINT}"
        return requests.post(url, json=payload)

    @staticmethod
    def get_orders(params=None):
        """Получает список заказов (с фильтрами)."""
        url = f"{BASE_URL}{ORDERS_ENDPOINT}"
        return requests.get(url, params=params)


    