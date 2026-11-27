import pytest
import requests

def test_users_and():
    response = requests.get(
        "https://jsonplaceholder.typicode.com/users"
    )
    
    assert response.status_code == 200
    
    data = response.json()
    
    count = 0 
    
    for user in data:
        if user["address"]["city"] == "Gwenborough" and user["name"] == "Leanne Graham":
            count += 1 
            
    assert count == 1