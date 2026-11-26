import requests
import pytest 

@pytest.mark.parametrize(
    "user_id,expected_status",
    [
        (1,200),
        (999,404)
    ]
)

def test_user_status(user_id, expected_status):

    response = requests.get(
        f"https://jsonplaceholder.typicode.com/users/{user_id}"
    )

    assert response.status_code == expected_status
    assert response.status_code == expected_status