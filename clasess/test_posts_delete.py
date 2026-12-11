import requests
import pytest


def test_delete_case():

    response = requests.delete(
        "https://jsonplaceholder.typicode.com/posts/1"
    )

    assert response.status_code == 200

    data = response.json()

    assert data == {}