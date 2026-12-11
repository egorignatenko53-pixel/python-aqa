import requests
import pytest



def test_create_post():

    payload = {
        "title": "My first API test",
        "body": "Learning Python Automation",
        "userId": 1
    }


    response = requests.post(
        "https://jsonplaceholder.typicode.com/posts",
        json = payload
    )

    

    assert response.status_code == 201

    data = response.json()

    assert data["title"] == "My first API test"
    assert data["body"] == "Learning Python Automation"
    assert data["userId"] == 1
    assert "id" in data