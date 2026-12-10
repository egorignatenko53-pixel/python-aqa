import requests
import pytest


@pytest.fixture
def user_data():
    print("Подготовка тестовых данных")

    response = requests.get(
        "https://jsonplaceholder.typicode.com/users"
    )

    assert response.status_code == 200

    yield response.json()

    print("Очистка после теста")


def test_users_count(user_data):
    assert len(user_data) == 10