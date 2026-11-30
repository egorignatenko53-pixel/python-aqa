import requests

def test_unique_user_ids():
    response = requests.get(
        "https://jsonplaceholder.typicode.com/users"
)

    assert response.status_code == 200

    data = response.json()

    user_ids = []

    for user in data:
        user_ids.append(user["id"])
        
    assert len(user_ids) == len(set(user_ids))
    assert len(user_ids) == 10
