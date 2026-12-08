import requests

def test_posts_all():
    
    response = requests.get(
        "https://jsonplaceholder.typicode.com/users"
)

    assert response.status_code == 200

    data = response.json()
    
    response1 = requests.get(
        "https://jsonplaceholder.typicode.com/posts"
    )
    
    assert response1.status_code == 200
    
    data1 = response1.json()
    
    post_counts = {}
    
    for post in data1:
        user_id = post["userId"]
        
        if user_id in post_counts:
            post_counts[user_id] += 1
        else:
            post_counts[user_id] = 1
            
    for user in data:
        assert post_counts.get(user["id"],0) == 10