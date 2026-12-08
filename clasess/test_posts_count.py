import requests 
import pytest

def test_posts_count():
    response = requests.get(
        "https://jsonplaceholder.typicode.com/posts"
)

    assert response.status_code == 200 

    data = response.json()

    post_counts = {}
    
    for post in data:
        user_id = post["userId"]
        if user_id in post_counts:
            post_counts[user_id] +=1
        else:
            post_counts[user_id] = 1

    for count in post_counts.values():
        assert count == 10
        