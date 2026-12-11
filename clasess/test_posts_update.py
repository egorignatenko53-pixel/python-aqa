import requests
import pytest

def test_update_post():

    payload = {
        "title": "Updated post",
        "body": "Updated text",
        "userId": 1
}

    response = requests.put(
        "https://jsonplaceholder.typicode.com/posts/1",
        json=payload
    )

    assert response.status_code == 200

    data = response.json()

    assert data["title"] == "Updated post"
    assert data["body"] == "Updated text"
    assert data["userId"] == 1
    assert data["id"] == 1