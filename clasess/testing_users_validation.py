import pytest
import requests

def test_users_validation():
    response = requests.get(
        "https://jsonplaceholder.typicode.com/users"
    )

    assert response.status_code == 200 

    data = response.json()

    assert len(data) == 10

    for user in data:
        assert isinstance(user["name"],str)
        assert user["name"]
        assert isinstance(user["email"],str)
        assert user["email"]
        assert isinstance(user["address"],dict)
        assert user["address"]["city"]