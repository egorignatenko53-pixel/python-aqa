import pytest
import requests

def test_posts_count():
    
    response = requests.get(
        "https://jsonplaceholder.typicode.com/users"
    )
    
    assert response.status_code == 200
    
    response1 = requests.get(
            "https://jsonplaceholder.typicode.com/posts"
        )
    
    assert response1.status_code == 200
    
    data = response.json()
    data1 = response1.json()
    
    post_counts = {}
    
    for posts in data1:
        user_id = posts["userId"]
        
        if user_id in post_counts:
            post_counts[user_id] += 1
        else:
            post_counts[user_id] = 1
            
  