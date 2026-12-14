import pytest
import requests

@pytest.mark.parametrize("user_id, expected_status", [
    (0,404),
    (-1,404),
    (999,404),
    (1000,404)
])
def test_example(user_id, expected_status):

    response = requests.get(
        f"https://jsonplaceholder.typicode.com/users/{user_id}"
    )

    data = response.json()

    assert response.status_code == expected_status
    assert data == {}