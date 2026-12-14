import requests


def get_users(base_url):
    response_users = requests.get(
        f"{base_url}/users"
    )

    return response_users


def get_user(base_url, user_id):
    response_user_id = requests.get(
        f"{base_url}/users/{user_id}"
    )

    return response_user_id



def get_user_posts(base_url, user_id):
    response_posts_user_id =requests.get(
        f"{base_url}/users/{user_id}/posts"
    )

    return response_posts_user_id