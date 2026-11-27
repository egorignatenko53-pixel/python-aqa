import pytest 
import requests


def test_required_fields():

    response = requests.get(
        "https://jsonplaceholder.typicode.com/users/1"
    )

    data = response.json()

    assert response.status_code == 200

    assert "id" in data
    assert "name" in data
    assert "email" in data
    assert "username" in data
    assert "address" in data