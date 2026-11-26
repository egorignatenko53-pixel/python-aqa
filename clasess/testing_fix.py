import pytest
import requests

@pytest.fixture
def user_dat():
    return {"id": 101,"name": "Egor","role": "QA"}

def test_user_id(user_dat):
    assert user_dat["id"] == 101

def test_user_role(user_dat):
    assert user_dat["role"] == "QA"

print()

@pytest.fixture
def user_data():
    response = requests.get(
    "https://jsonplaceholder.typicode.com/users/1"
)
    assert response.status_code == 200 
    data = response.json()
    return data

def test_user_name(user_data):
    assert user_data["name"] == "Leanne Graham"

def test_user_email(user_data):
    assert user_data["email"]