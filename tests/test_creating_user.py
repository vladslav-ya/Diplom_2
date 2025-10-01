import requests
import random
import string
import data
import allure


def generate_random_string(length):
    letters = string.ascii_lowercase
    random_string = ''.join(random.choice(letters) for _ in range(length))
    return random_string


class TestCreatingUser:

    @allure.title('Проверка позитивного сценария создания пользователя')
    @allure.description('Все обязательные поля заполнены при создании')
    def test_register_new_user_positive_check_response(self):
        name = generate_random_string(10)
        password = generate_random_string(10)
        email = f"{generate_random_string(10)}@yandex.ru"

        payload = {
            "name": name,
            "password": password,
            "email": email
        }

        response = requests.post(f'{data.TEST_URL}/api/auth/register', data=payload)

        assert response.status_code == 200, "Response code is not 200"
        assert response.json()["success"] == True, "Success is not True"
        assert response.json()["user"]["email"], "No email"
        assert response.json()["user"]["name"], "No name"
        assert response.json()["accessToken"], "No access token"
        assert response.json()["refreshToken"], "No refresh token"

    @allure.title('Проверка создание одинаковых пользоватлей')
    @allure.description('Создание пользователя, после создание пользователя с теми же данными')
    def test_cant_create_similar_new_user_check_response(self):
        name = generate_random_string(10)
        password = generate_random_string(10)
        email = f"{generate_random_string(10)}@yandex.ru"

        payload = {
            "name": name,
            "password": password,
            "email": email
        }

        requests.post(f'{data.TEST_URL}/api/auth/register', data=payload)

        response_negative = requests.post(f'{data.TEST_URL}/api/auth/register', data=payload)
        assert response_negative.status_code == 403, "Response code is not 403"
        assert response_negative.json() == {"success": False, "message": "User already exists"}, "Wrong response body"

    @allure.title('Проверка создание пользователя без обязательного поля password')
    @allure.description('Негативный сценарий без поля password')
    def test_cant_create_new_user_without_required_field_check_response(self):
        name = generate_random_string(10)
        email = f"{generate_random_string(10)}@yandex.ru"

        payload = {
            "name": name,
            "email": email
        }

        response_negative = requests.post(f'{data.TEST_URL}/api/auth/register', data=payload)
        assert response_negative.status_code == 403, "Response code is not 403"
        assert response_negative.json() == {"success": False, "message": "Email, password and name are required fields"}, "Wrong response body"
