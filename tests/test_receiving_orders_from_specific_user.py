import requests
import data
import allure

from data import BURGER_NAME


class TestReceivingOrdersFromSpecificUser:

    @allure.title('Проверка получения заказа авторизованный пользователь')
    @allure.description('У пользователя существует заказы, авторизован')
    def test_receiving_orders_authorization_positive_check_response(self, create_new_order_return_number_and_token):
        number, token = create_new_order_return_number_and_token

        response = requests.get(f'{data.TEST_URL}/api/orders', headers={"Authorization": token})

        assert response.status_code == 200, "Response code is not 200"
        assert response.json()["success"] == True, "Success is not True"
        assert response.json()["orders"][0]["_id"], "No id"
        assert response.json()["orders"][0]["ingredients"], "No ingredients"
        assert response.json()["orders"][0]["status"] == "done", "Status is not done"
        assert response.json()["orders"][0]["name"] == BURGER_NAME, "Wrong burger name"
        assert response.json()["orders"][0]["createdAt"], "No createdAt"
        assert response.json()["orders"][0]["updatedAt"], "No updatedAt"
        assert response.json()["orders"][0]["number"] == number, "Wrong number"

    @allure.title('Проверка получения заказа неавторизованный пользователь')
    @allure.description('Пользователь неавторизован')
    def test_receiving_orders_non_authorization_negative_check_response(self):
        response = requests.get(f'{data.TEST_URL}/api/orders', headers={"Authorization": ""})

        assert response.status_code == 401, "Response code is not 401"
        assert response.json() == {"success": False, "message": "You should be authorised"}, "Wrong response body"
