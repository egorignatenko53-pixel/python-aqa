import pytest
import requests


def test_response_structure():

    response = requests.get(
        "https://jsonplaceholder.typicode.com/users/1"
    )



    required_fields = [
        "id", "name", "username",
        "email", "address", "company"
    ]



    assert response.status_code == 200

    data = response.json()



    for field in required_fields:
        assert field in data


    assert isinstance(data["id"],int)
    assert isinstance(data["name"],str)
    assert isinstance(data["username"],str)
    assert isinstance(data["email"],str)
    assert isinstance(data["address"],dict)
    assert isinstance(data["company"],dict)
    assert "city" in data["address"] and "street" in data["address"]