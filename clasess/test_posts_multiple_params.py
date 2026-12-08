import requests


def test_multiple():

    response = requests.get(
        "https://jsonplaceholder.typicode.com/posts",
        params={
        "userId": 1,
        "id": 1
}
)
    
    assert response.status_code == 200
    
    data = response.json()
    
    assert len(data) == 1
    assert data[0]["userId"] == 1
    assert data[0]["id"] == 1
    assert isinstance(data[0]["title"], str)