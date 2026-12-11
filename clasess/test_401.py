import requests


def test_test_unauthorized():

    response = requests.get(
        "https://httpbin.org/basic-auth/testuser/testpass"
    )

    assert response.status_code == 401