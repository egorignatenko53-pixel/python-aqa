import requests

def test_user_params():
    response = requests.get(
        "https://jsonplaceholder.typicode.com/posts",
        params={"userId":1}
)

    assert response.status_code == 200
    
    data = response.json()
    
    assert len(data) == 10 
    
    for post in data:
        assert post["userId"] == 1