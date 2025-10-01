import requests
import random
import string
import pytest
import data
import json

from data import INGREDIENTS


@pytest.fixture(scope="class")
def register_new_user_and_return_credentials():
    def generate_random_string(length):
        letters = string.ascii_lowercase
        random_string = ''.join(random.choice(letters) for _ in range(length))
        return random_string

    login_pass = []

    name = generate_random_string(10)
    password = generate_random_string(10)
    email = f"{generate_random_string(10)}@yandex.ru"

    payload = {
        "name": name,
        "password": password,
        "email": email
    }

    response = requests.post(f'{data.TEST_URL}/api/auth/register', data=payload)

    if response.status_code == 200:
        login_pass.append(name)
        login_pass.append(password)
        login_pass.append(email)
        login_pass.append(response.json()["accessToken"])

    yield login_pass
    if len(login_pass) != 0:
        delete_response = requests.delete(f'{data.TEST_URL}/api/auth/user', headers={"Authorization": login_pass[3]})
        assert delete_response.status_code == 202

@pytest.fixture(scope="class")
def get_hash_ingredients():
    ingredients_response = requests.get(f'{data.TEST_URL}/api/ingredients')
    ingredients = ingredients_response.json()["data"]

    name_to_id = {item["name"]: item["_id"] for item in ingredients}

    return [name_to_id.get(name) for name in INGREDIENTS]

@pytest.fixture(scope="class")
def create_new_order_return_number_and_token(register_new_user_and_return_credentials, get_hash_ingredients):
    name, password, email, token = register_new_user_and_return_credentials

    payload = {
        "ingredients": get_hash_ingredients
    }

    response = requests.post(f'{data.TEST_URL}/api/orders', data=payload, headers={"Authorization": token})

    if response.status_code == 200:
        return response.json()["order"]["number"], token
    return None
