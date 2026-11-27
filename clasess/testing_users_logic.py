import pytest
import requests

def test_users_logic():
    
    response = requests.get(
        "https://jsonplaceholder.typicode.com/users"
    )
    
    assert response.status_code == 200 
    
    data = response.json()
    
    count = 0 
    
    for user in data:
        if (user["address"]["city"] == "Gwenborough" or user["address"]["city"] == "Wisokyburgh" ) and user["id"] <= 2:
            count += 1
            
    assert count == 2