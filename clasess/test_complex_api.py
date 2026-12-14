import pytest 
import requests

@pytest.fixture
def base_url():

    return "https://jsonplaceholder.typicode.com"


@pytest.mark.parametrize("user_id , expected_status" , [
    (1,200),
    (5,200),
    (10,200),
    (0,404),
    (999,404)
])
def test_complex_api(base_url, user_id, expected_status):
    response = requests.get(
        f"{base_url}/users/{user_id}"
    )

    assert response.status_code == expected_status 

    data = response.json()

    required_fields = [
            "id", "name", "email", "address"
        ]

    if response.status_code == 200:
        for field in required_fields:
            assert field in data


        assert isinstance(data["id"],int)
        assert isinstance(data["name"],str)
        assert isinstance(data["email"],str)
        assert isinstance(data["address"],dict)
        assert "city" in data["address"] and "street" in data["address"]
        assert data["id"] == user_id

    elif response.status_code == 404:
        assert data == {}
        
        with pytest.raises(requests.exceptions.HTTPError):
            response.raise_for_status()