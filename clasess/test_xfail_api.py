import requests
import pytest


@pytest.mark.xfail(reason="Известный баг: количество пользователей")
def test_users_count():

    response = requests.get(
        "https://jsonplaceholder.typicode.com/users"
    )
        
    assert response.status_code == 200
        
    data = response.json()
    
    assert len(data) == 11


def test_posts_api():

    response1 = requests.get(
        "https://jsonplaceholder.typicode.com/posts"
    )
        
    assert response1.status_code == 200
        
    data = response1.json()
    
    assert len(data) == 100