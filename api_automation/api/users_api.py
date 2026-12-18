import requests
from api.base_api import BaseApi

# def get_users(base_url):
#     response_users = requests.get(
#         f"{base_url}/users"
#     )

#     return response_users


# def get_user(base_url, user_id):
#     response_user_id = requests.get(
#         f"{base_url}/users/{user_id}"
#     )

#     return response_user_id



# def get_user_posts(base_url, user_id):
#     response_posts_user_id =requests.get(
#         f"{base_url}/users/{user_id}/posts"
#     )

    # return response_posts_user_id


class UsersApi(BaseApi):

    def get_users(self):
        response = requests.get(
            f"{self.base_url}/users"
        )

        return response


    def get_user(self, user_id):
            response = requests.get(
                f"{self.base_url}/users/{user_id}"
            )
    
            return response


    def get_user_posts(self, user_id):
                response = requests.get(
                    f"{self.base_url}/users/{user_id}/posts"
                )
        
                return response