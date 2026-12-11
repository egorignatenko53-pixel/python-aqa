import requests


def test_404():


    response = requests.get(
        "https://httpbin.org/status/400"
    )

    assert response.status_code == 400