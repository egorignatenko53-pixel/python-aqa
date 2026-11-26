import requests


name = "Leanne Graham"
status_code = 200
email = "asdasdasd@mail.ru"


def test_status_code():
    assert status_code == 200

def test_user_name():
    assert name == "Leanne Graham"

def test_user_email():
    assert email


print()

response = requests.get(
    "https://jsonplaceholder.typicode.com/users/1"
)

data = response.json()

def test_status_code():
    assert response.status_code == 200

def test_user_name():
    assert data["name"] == "Leanne Graham"

def test_user_email():
    assert data["email"]

def test_user_id():
    assert data["id"] == 1

def test_userusername():
    assert data["username"] == "Bret"

def test_user_id_type():
    assert isinstance(data["id"],int)

def test_user_name_type():
    assert isinstance(data["name"],str)

def test_user_city():
    assert data["address"]["city"] == "Gwenborough"


def test_user_city_type():
    assert isinstance(data["address"]["city"], str)

def test_user_address_type():
    assert isinstance(data["address"],dict)

def test_user_address_city_exists():
    assert "city" in data["address"]

def test_user_street():
    assert data["address"]["street"] == "Kulas Light"

def test_user_zipcode_type():
    assert isinstance(data["address"]["zipcode"],str)

def test_geo_type():
    assert isinstance(data["address"]["geo"], dict)

def test_geo_lat():
    assert data["address"]["geo"]["lat"] == "-37.3159"

def test_geo_lng_type():
    assert isinstance(data["address"]["geo"]["lng"],str)
