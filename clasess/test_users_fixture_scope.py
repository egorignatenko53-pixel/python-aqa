import requests
import pytest

@pytest.fixture(scope="module")
def users_data():

    print("Выполняется GET-запрос")

    response = requests.get(
        "https://jsonplaceholder.typicode.com/users"
    )
    
    assert response.status_code == 200
    
    return response.json()

    
    
def test_users_count(users_data):
    
    assert len(users_data) == 10
    
    
    
def test_user_id(users_data):
    for user in users_data:
        assert "id" in user