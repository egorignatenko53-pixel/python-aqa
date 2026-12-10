import requests
import pytest


@pytest.fixture(scope="session")
def users_data():
    
    response = requests.get(
        "https://jsonplaceholder.typicode.com/users"
    )

    assert response.status_code == 200

    yield response.json()




@pytest.fixture(scope="session")
def posts_data():
    
    response = requests.get(
        "https://jsonplaceholder.typicode.com/posts"
    )

    assert response.status_code == 200

    yield response.json()


@pytest.fixture(autouse=True)
def test_lifecycle():
    
    print("Начало теста")
    
    yield

    print("Завершение теста")