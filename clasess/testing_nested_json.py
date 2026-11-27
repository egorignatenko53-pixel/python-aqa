import pytest
import requests

def test_nested_fields():

    response = requests.get(
        "https://jsonplaceholder.typicode.com/users/1"
    )

    assert response.status_code == 200 

    data = response.json()

    assert isinstance(data["address"],dict)
    assert data["address"]["city"] == "Gwenborough"
    assert isinstance(data["address"]["geo"],dict)
    assert data["address"]["geo"]["lat"] == "-37.3159"
    assert isinstance(data["company"],dict)
    assert data["company"]["name"] == "Romaguera-Crona"