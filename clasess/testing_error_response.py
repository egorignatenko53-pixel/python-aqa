import pytest
import requests

def test_error_response():

    response = requests.get(
        "https://jsonplaceholder.typicode.com/users/999"
    )

    assert response.status_code == 404
    print(response.text)
    data = response.json()
    print(response.headers.get("Content-Type"))
    assert data == {}
    assert isinstance(data, dict)

