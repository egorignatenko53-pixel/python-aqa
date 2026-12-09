import requests
import pytest


def test_api_ex():

    response = requests.get(
        "https://jsonplaceholder.typicode.com/invalid-endpoint"
    )

    assert response.status_code == 404

    with pytest.raises(requests.exceptions.HTTPError) as exc_info:
        response.raise_for_status()

    assert "404" in str(exc_info.value)