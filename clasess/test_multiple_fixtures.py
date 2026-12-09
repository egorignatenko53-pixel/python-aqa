import requests
import pytest

@pytest.fixture
def users_data():
    response = requests.get(
        "https://jsonplaceholder.typicode.com/users"
    )

    assert response.status_code == 200

    return response.json()


@pytest.fixture
def posts_data():
    response = requests.get(
        "https://jsonplaceholder.typicode.com/posts"
    )

    assert response.status_code == 200

    return response.json()


def test_posts_users(users_data, posts_data):
    user_ids = [user["id"] for user in users_data]

    for post in posts_data:
        assert post["userId"] in user_ids