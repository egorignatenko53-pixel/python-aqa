import pytest
import requests

def test_users_or():
    response = requests.get(
        "https://jsonplaceholder.typicode.com/users"
    )
    
    assert response.status_code == 200 
    
    data = response.json()
    
    count = 0 
    
    for user in data:
        if user["address"]["city"] == "Gwenborough" or user["address"]["city"] == "Wisokyburgh":
            count += 1
            
    assert count == 2