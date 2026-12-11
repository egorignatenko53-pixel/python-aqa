import requests 
import pytest




def test_api_exception():


    response = requests.get(
        "https://jsonplaceholder.typicode.com/invalid-endpoint"
    )


    assert response.status_code == 404

    with pytest.raises(requests.exceptions.HTTPError):
        response.raise_for_status()