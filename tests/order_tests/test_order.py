# tests/order_tests/test_order.py
import pytest
import allure
import random
import time
from utils.payloads import CREATE_ORDER_TEMPLATE

class TestCreateOrder:

    @allure.title("Создание заказа: проверка цветов и track")
    @allure.description("Проверяет 4 сценария: без цвета, BLACK, GREY, оба цвета. Требование: должен вернуться track.")
    @pytest.mark.parametrize("colors", [
        [],                 
        ["BLACK"],          
        ["GREY"],           
        ["BLACK", "GREY"]   
    ])
    def test_create_order_with_colors(self, colors, api):
        with allure.step(f"Подготавливаем данные: цвета = {colors}"):
            payload = CREATE_ORDER_TEMPLATE.copy()
            payload["color"] = colors
            payload["address"] = f"Panda, {random.randint(10000, 99999)} apt. {int(time.time())}"

        with allure.step("Отправляем POST-запрос на создание заказа"):
            response = api.create_order(payload)

        with allure.step("Проверяем статус ответа (должен быть 201)"):
            assert response.status_code == 201, (
                f"Ожидался статус 201, но получен {response.status_code}. "
                f"Тело ответа сервера: {response.text}")

        with allure.step("Проверяем наличие track в ответе"):
            json_response = response.json()
            
            assert "track" in json_response, "В ответе отсутствует поле 'track'"
            
            track_value = json_response["track"]
            assert isinstance(track_value, int), f"Track должен быть числом, а получен: {track_value}"
            assert track_value > 0, f"Track должен быть положительным: {track_value}"


class TestGetOrders:

    @allure.title("Получение списка заказов: непустой список")
    def test_get_orders_non_empty(self, api, created_order):
        """Проверяет, что при наличии заказов возвращается корректный список."""
        with allure.step("Отправляем GET‑запрос на получение списка заказов"):
            response = api.get_orders()

        with allure.step("Проверяем статус ответа"):
            assert response.status_code == 200, f"Ожидался статус 200, но получен {response.status_code}"

        with allure.step("Проверяем структуру ответа и первого заказа"):
            json_response = response.json()
            assert "orders" in json_response, "В ответе отсутствует ключ 'orders'"
            assert isinstance(json_response["orders"], list), "Ключ 'orders' должен содержать список"

            first_order = json_response["orders"][0]
            
            assert isinstance(first_order, dict), "Каждый заказ должен быть словарём"
            assert "id" in first_order, "У заказа должен быть ключ 'id'"
            assert "track" in first_order, "У заказа должен быть ключ 'track'" 

    @allure.title("Получение заказов по courierId")
    def test_get_orders_by_courier_id(self, api, created_order):
        courier_id = created_order["courier_id"]

        with allure.step(f"Отправляем запрос с courierId={courier_id}"):
            params = {"courierId": courier_id}
            response = api.get_orders(params)

        with allure.step("Проверяем статус и структуру ответа"):
            assert response.status_code == 200
            json_response = response.json()
            assert "orders" in json_response
            assert isinstance(json_response["orders"], list)

            assert len(json_response["orders"]) > 0, "Ожидался хотя бы один заказ для этого курьера"
            
            first_order = json_response["orders"][0]
            assert first_order.get("courierId") == courier_id, "Заказ должен принадлежать указанному курьеру"

    @allure.title("Получение заказов с ограничением limit")
    def test_get_orders_with_limit(self, api):
        limit = 10
        params = {"limit": limit}

        with allure.step(f"Отправляем запрос с limit={limit}"):
            response = api.get_orders(params)

        with allure.step("Проверяем статус и ограничение"):
            assert response.status_code == 200
            json_response = response.json()
            orders_count = len(json_response["orders"])
            assert orders_count <= limit, f"Количество заказов ({orders_count}) превышает limit ({limit})"

    @allure.title("Получение заказов с несуществующим courierId — ошибка 404")
    def test_get_orders_nonexistent_courier(self, api):
        nonexistent_id = 99999
        params = {"courierId": nonexistent_id}

        with allure.step(f"Отправляем запрос с несуществующим courierId={nonexistent_id}"):
            response = api.get_orders(params)

        with allure.step("Проверяем ошибку 404"):
            assert response.status_code == 404, f"Ожидался 404, но получен {response.status_code}"
            json_response = response.json()
            assert "message" in json_response, "В ответе ошибки должен быть ключ 'message'"
            assert "Курьер с идентификатором" in json_response["message"], "Сообщение об ошибке некорректно"