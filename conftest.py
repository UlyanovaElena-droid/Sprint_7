# conftest.py
import pytest
import random
import time
from api_methods import ApiMethods
from utils.payloads import CREATE_COURIER_TEMPLATE, CREATE_ORDER_TEMPLATE, generate_unique_login


@pytest.fixture
def api():
    return ApiMethods()

@pytest.fixture
def registered_courier(api):
    """Фикстура: создаёт курьера, возвращает его данные, удаляет курьера после теста, даже если тест упал."""
    login = generate_unique_login()
    payload = CREATE_COURIER_TEMPLATE.copy()
    payload["login"] = login

    response = api.create_courier(payload)
    courier_id = response.json().get("id") 
    password = payload["password"] 

    try:
        yield {
            "login": login,
            "password": password, 
            "id": courier_id
        }
    finally:
        if courier_id:
            api.delete_courier(courier_id) 

@pytest.fixture
def created_order(api):
    """Создаёт курьера и заказ для него."""
    login = generate_unique_login()
    payload_courier = CREATE_COURIER_TEMPLATE.copy()
    payload_courier["login"] = login
    
    resp_courier = api.create_courier(payload_courier)
    courier_id = resp_courier.json().get("id")

    address = f"Panda, {random.randint(10000, 99999)} apt. {int(time.time())}"
    payload_order = CREATE_ORDER_TEMPLATE.copy()
    payload_order["address"] = address
    payload_order["courierId"] = courier_id 
    
    resp_order = api.create_order(payload_order)
    order_id = resp_order.json().get("track")
    
    try:
        yield {
            "order_id": order_id,
            "courier_id": courier_id
        }
    finally:
        if courier_id:
            api.delete_courier(courier_id) 
