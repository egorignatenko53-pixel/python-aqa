import requests


def test_posts_all():
    
    response = requests.get(
        "https://jsonplaceholder.typicode.com/users"
)

    assert response.status_code == 200

    user_data = response.json()
    
    response1 = requests.get(
        "https://jsonplaceholder.typicode.com/posts"
    )
    
    assert response1.status_code == 200
    
    posts_data = response1.json()
    
    post_counts = {}
    
    for post in posts_data:
        user_id = post["userId"]
        
        if user_id in post_counts:
            post_counts[user_id] += 1
        else:
            post_counts[user_id] = 1
            
    
    user_data.append({"id": 999})
    
    unexpected_users = []
    
    for user in user_data:
        
        check = post_counts.get(user["id"],0)
        
        if check  != 10:
            unexpected_users.append(user["id"])
            
    actual = unexpected_users
    expected = [999]

    assert actual == expected