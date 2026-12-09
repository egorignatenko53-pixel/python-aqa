import requests
import pytest

def test_api_ex():

    response = requests.get(
        "https://jsonplaceholder.typicode.com/invalid-endpoint"
    )

    assert response.status_code == 404

    with pytest.raises(
        requests.exceptions.HTTPError,
        match="404"
        ):
        response.raise_for_status()

    