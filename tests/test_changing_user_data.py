import requests
import data
import allure


class TestChangingUserData:

    @allure.title('Проверка изменение данных авторизованного пользователя')
    @allure.description('Создание пользователя через фикстуру, проверка позитивного сценария изменения данных пользователя')
    def test_changing_users_data_positive_check_response(self, register_new_user_and_return_credentials):
        name, password, email, token = register_new_user_and_return_credentials

        payload = {"name": "positive_changing"}
        response = requests.patch(f'{data.TEST_URL}/api/auth/user', data=payload, headers={"Authorization": token})

        assert response.status_code == 200, "Response code is not 200"
        assert response.json()["success"] == True, "Success is not True"
        assert response.json()["user"]["email"] == email, "Wrong email"
        assert response.json()["user"]["name"] == "positive_changing", "Wrong name"

    @allure.title('Проверка изменение данных неавторизованного пользователя')
    @allure.description('Проверка негативного сценария изменения данных пользователя')
    def test_changing_users_data_negative_check_response(self):
        payload = {"name": "negative_changing"}
        response = requests.patch(f'{data.TEST_URL}/api/auth/user', data=payload, headers={"Authorization": ""})

        assert response.status_code == 401, "Response code is not 401"
        assert response.json() == {"success": False, "message": "You should be authorised"}, "Wrong response body"
