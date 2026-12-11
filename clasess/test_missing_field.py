import requests


def test_bad_authorization():


    payload = {
        "email": "eve.holt@reqres.in"
    }

    response = requests.post(
        "https://reqres.in/api/login",
        json=payload
    )

    assert response.status_code == 400

    data = response.json()

    assert data["error"] == "Missing password"