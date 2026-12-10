import requests
import pytest


@pytest.fixture
def posts_data():
    
    response = requests.get(
        "https://jsonplaceholder.typicode.com/posts"
    )

    assert response.status_code == 200

    return response.json()