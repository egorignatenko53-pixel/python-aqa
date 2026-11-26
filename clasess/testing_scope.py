import requests
import pytest

@pytest.fixture(scope='module')
def user_data():
    print("Выполняется GET-запрос")
    
    
    response = requests.get(
        "https://jsonplaceholder.typicode.com/users/1"
    )

    assert response.status_code == 200

    data = response.json()
    return data



def test_user_id(user_data):
    assert user_data["id"] == 1

def test_user_name(user_data):
    assert user_data["name"] == "Leanne Graham"

def test_user_email(user_data):
    assert user_data["email"]

