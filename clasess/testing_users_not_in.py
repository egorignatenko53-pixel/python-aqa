import pytest
import requests

def test_users_not_in():
    
    response = requests.get(
        "https://jsonplaceholder.typicode.com/users"
    )
    
    assert response.status_code == 200
    
    data = response.json()
    
    excluded_cities = ["Gwenborough", "Wisokyburgh"]
    
    count = 0 
    
    for user in data:
        if user["address"]["city"] not in excluded_cities:
            count +=1
            
    assert count == 8 