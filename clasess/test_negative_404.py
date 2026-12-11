import requests


def test_invalid_endpoint():

    response = requests.get(
        "https://jsonplaceholder.typicode.com/invalid-endpoint"
    )

    assert response.status_code == 404

    

