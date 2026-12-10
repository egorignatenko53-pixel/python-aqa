
import requests
import pytest


@pytest.mark.parametrize("user_id", [1, 2, 3])
def test_posts_by_user(user_id):
    
    response = requests.get(
        "https://jsonplaceholder.typicode.com/posts",
        params={"userId": user_id}
    )

    assert response.status_code == 200

    data = response.json()

    assert len(data) == 10

    for post in data:
        assert post["userId"] == user_id
