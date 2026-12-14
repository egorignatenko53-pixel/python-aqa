import pytest 
import requests


@pytest.mark.parametrize("status_code",[400, 401, 403, 404, 500])
def test_negative_status(status_code):

    response = requests.get(
        f"https://httpbin.org/status/{status_code}"
    )

    assert response.status_code == status_code