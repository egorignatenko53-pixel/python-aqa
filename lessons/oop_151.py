import requests

class APIclient:
    def __init__(self,base_url):
        self.base_url = base_url


    def get_users(self):
        response = requests.get(
            f"{self.base_url}/users"
        )

        return response


client = APIclient("https://jsonplaceholder.typicode.com")


response = client.get_users()
print(response.status_code)