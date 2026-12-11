import requests
import pytest

def test_patch_case():

    payload = {
        "title" : "Update PATCH"
    }


    response = requests.patch(
        "https://jsonplaceholder.typicode.com/posts/1",
        json=payload
    )

    assert response.status_code == 200

    data = response.json()


    assert data["title"] == "Update PATCH"
    assert data["id"] == 1