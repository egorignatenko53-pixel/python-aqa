import pytest
import requests

def test_user_fields():

    response = requests.get(
        "https://jsonplaceholder.typicode.com/users/1"
    )

    data = response.json()

    assert response.status_code == 200
    assert isinstance(data["id"],int)
    assert data["id"] == 1
    assert isinstance(data["name"],str)
    assert data["name"]
    assert isinstance(data["email"],str)
    assert data["email"]
    assert isinstance(data["address"],dict)
