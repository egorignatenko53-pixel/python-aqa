import requests


def test_forbidden():

    response = requests.get(
        "https://httpbin.org/status/403"
    )

    assert response.status_code == 403