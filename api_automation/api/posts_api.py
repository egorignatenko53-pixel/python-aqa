import requests
from api.base_api import BaseApi



# def get_posts(base_url):
#     response_users = requests.get(
#         f"{base_url}/posts"
#     )

#     return response_users


# def get_post(base_url, post_id):
#     response_post_id = requests.get(
#         f"{base_url}/posts/{post_id}"
#     )

#     return response_post_id

class PostsApi(BaseApi):

    def get_posts(self):
        response = requests.get(
            f"{self.base_url}/posts"
        )

        return response


    def get_post(self, post_id):
        response = requests.get(
            f"{self.base_url}/posts/{post_id}"
        )

        return response
