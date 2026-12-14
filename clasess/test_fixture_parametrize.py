import pytest
import requests


@pytest.fixture
def base_url():

    return "https://jsonplaceholder.typicode.com"


@pytest.mark.parametrize("user_id", [1, 2, 3, 5, 10])
def test_user(base_url, user_id):

    response = requests.get(
        f"{base_url}/users/{user_id}"
    )

    data = response.json()

    assert response.status_code == 200 
    assert data["id"] == user_id