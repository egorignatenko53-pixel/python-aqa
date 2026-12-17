import requests

class APIclient:
    def __init__(self,base_url):
        self.base_url = base_url


    def get_users(self):
        response = requests.get(
            f"{self.base_url}/users"
        )

        return response


    def get_user(self,user_id):
        response1 = requests.get(
            f"{self.base_url}/users/{user_id}"
        )

        return response1

    def get_posts(self):
        response2 = requests.get(
            f"{self.base_url}/posts"
        )

        return response2



client = APIclient("https://jsonplaceholder.typicode.com")

response = client.get_users()
assert response.status_code == 200 
data = response.json()
assert len(data) == 10


response1 = client.get_user(5)
assert response1.status_code == 200
data1 = response1.json()
assert data1["id"] == 5


response2 = client.get_posts()
assert response2.status_code == 200
data = response2.json()
assert len(data) == 100 