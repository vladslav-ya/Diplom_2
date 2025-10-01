import requests
import data
import allure


class TestLoginUser:

    @allure.title('Проверка логин пользователя')
    @allure.description('Создание пользователя через фикстуру, проверка позитивного сценария логина')
    def test_login_user_positive_check_response(self, register_new_user_and_return_credentials):
        name, password, email, token = register_new_user_and_return_credentials

        payload = {
            "email": email,
            "password": password
        }

        response = requests.post(f'{data.TEST_URL}/api/auth/login', data=payload)

        assert response.status_code == 200, "Response code is not 200"
        assert response.json()["success"] == True, "Success is not True"
        assert response.json()["user"]["email"], "No email"
        assert response.json()["user"]["name"], "No name"
        assert response.json()["accessToken"], "No access token"
        assert response.json()["refreshToken"], "No refresh token"

    @allure.title('Проверка логин пользователя с несуществющим логином и паролем')
    @allure.description('Проверка негативного сценария логина')
    def test_wrong_credentials_check_response(self):
        email, password = data.WRONG_CREDENTIALS

        payload = {
            "email": email,
            "password": password
        }

        response = requests.post(f'{data.TEST_URL}/api/auth/login', data=payload)

        assert response.status_code == 401, "Response code is not 401"
        assert response.json() == {"success": False, "message": "email or password are incorrect"}, "Wrong response body"
