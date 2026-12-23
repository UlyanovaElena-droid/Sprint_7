# utils/payloads.py
import random
import string
import time

def generate_unique_login():
    """Генерирует гарантированно уникальный логин"""
    timestamp = int(time.time())
    random_part = ''.join(random.choice(string.ascii_lowercase) for _ in range(8))
    return f"{random_part}_{timestamp}"

# Шаблон данных для создания курьера
CREATE_COURIER_TEMPLATE = {
    "login": None, 
    "password": "password123",
    "firstName": "TestName"
}

# Базовые payload для тестов логина
LOGIN_SUCCESS_TEMPLATE = {
    "login": None,
    "password": None
}

LOGIN_MISSING_LOGIN_TEMPLATE = {
    "password": None
}

LOGIN_MISSING_PASSWORD_TEMPLATE = {
    "login": None
}

LOGIN_EMPTY_TEMPLATE = {}

LOGIN_WRONG_PASSWORD_TEMPLATE = {
    "login": None,
    "password": "wrong_password_123"
}

LOGIN_NON_EXISTENT_USER_TEMPLATE = {
    "login": "fake_login_12345",
    "password": "any_password"
}
# Шаблоны для заказов
CREATE_ORDER_TEMPLATE = {
    "firstName": "Vasyatko",
    "lastName": "Pupkin",
    "address": "Panda, 59 apt.",
    "metroStation": 4,
    "phone": "+7 999 888 77 66",
    "rentTime": 5,
    "deliveryDate": "2020-06-06",
    "comment": "Spasibo-Pogaluysta",
    "color": [] 
} 

GET_ORDERS_BASE_PARAMS = {
    "limit": 30,
    "page": 0
}

