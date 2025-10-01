import requests
import data
import allure

from data import BURGER_NAME, WRONG_INGREDIENTS


class TestCreatingOrder:

    @allure.title('Проверка создния заказа с авторизацией и ингредиентами')
    @allure.description('Создание заказа с авторизацией и ингредиентами')
    def test_creating_order_authorization_ingredients_positive_check_response(self, get_hash_ingredients, register_new_user_and_return_credentials):
        name, password, email, token = register_new_user_and_return_credentials

        payload = {
            "ingredients": get_hash_ingredients
        }

        response = requests.post(f'{data.TEST_URL}/api/orders', data=payload, headers={"Authorization": token})

        assert response.status_code == 200, "Response code is not 200"
        assert response.json()["name"] == BURGER_NAME, "Wrong name"
        assert response.json()["order"]["number"], "Empty number"
        assert response.json()["success"] == True, "Success is not True"

    @allure.title('Проверка создния заказа без авторизации с ингредиентами')
    @allure.description('Создание заказа без авторизации с ингредиентами')
    def test_creating_order_without_authorization_ingredients_positive_check_response(self, get_hash_ingredients):
        payload = {
            "ingredients": get_hash_ingredients
        }

        response = requests.post(f'{data.TEST_URL}/api/orders', data=payload)

        assert response.status_code == 200, "Response code is not 200"
        assert response.json()["name"] == BURGER_NAME, "Wrong name"
        assert response.json()["order"]["number"], "Empty number"
        assert response.json()["success"] == True, "Success is not True"

    @allure.title('Проверка создния заказа без ингредиентов')
    @allure.description('Создание заказа без ингредиентов')
    def test_creating_order_without_ingredients_negative_check_response(self):
        payload = {
            "ingredients": ""
        }

        response = requests.post(f'{data.TEST_URL}/api/orders', data=payload)

        assert response.status_code == 400, "Response code is not 400"
        assert response.json() == {"success": False, "message": "Ingredient ids must be provided"}, "Wrong response body"

    @allure.title('Проверка создния заказа с неверным хешем ингредиентов')
    @allure.description('Создание заказа с неверным хешем ингредиентов')
    def test_creating_order_wrong_ingredients_negative_check_response(self):
        payload = {
            "ingredients": WRONG_INGREDIENTS
        }

        response = requests.post(f'{data.TEST_URL}/api/orders', data=payload)

        assert response.status_code == 500, "Response code is not 500"
