import pytest
import requests

def test_missing_ids():
    
    response = requests.get(
        "https://jsonplaceholder.typicode.com/users"
    )
    
    assert response.status_code == 200
    
    data = response.json()
    
    user_ids = []
    
    for user in data:
        user_ids.append(user["id"])
        
    expected_ids = set(range(1, 11))
    actual_ids = set(user_ids)
    missing_ids = expected_ids - actual_ids
    assert not missing_ids