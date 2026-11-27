import pytest
import requests

def test_users_list():
    response = requests.get(
        "https://jsonplaceholder.typicode.com/users"
    )

    assert response.status_code == 200

    data = response.json()

    assert len(data) == 10

    for user in data:
        assert "id" in user 
        assert "name" in user
        assert "email" in user
        assert isinstance(user["id"],int)