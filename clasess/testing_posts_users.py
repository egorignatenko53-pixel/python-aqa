import pytest
import requests

def test_posts_users():
    
    response = requests.get(
        "https://jsonplaceholder.typicode.com/users"
    )
    
    assert response.status_code == 200
    
    data = response.json()
    
    user_ids = []
    
    for user in data:
        user_ids.append(user["id"])
        
    actual_ids = set(user_ids)
    
    posts = requests.get(
        "https://jsonplaceholder.typicode.com/posts"
    )
    
    assert posts.status_code == 200
    
    posts_data = posts.json()
            
    for post in posts_data:
        assert post["userId"] in actual_ids 