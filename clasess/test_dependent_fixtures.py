import requests
import pytest


@pytest.fixture
def users_data():
    response = requests.get(
        "https://jsonplaceholder.typicode.com/users"
    )

    assert response.status_code == 200

    return response.json()


@pytest.fixture
def user_ids(users_data):
    user_id = [user["id"] for user in users_data]
    return user_id


def test_user_ids(user_ids):
    assert len(user_ids) == 10
    
    assert 1 in user_ids
