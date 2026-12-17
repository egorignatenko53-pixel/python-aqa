import requests


def get_posts(base_url):
    response_users = requests.get(
        f"{base_url}/posts"
    )

    return response_users


def get_post(base_url, post_id):
    response_post_id = requests.get(
        f"{base_url}/posts/{post_id}"
    )

    return response_post_id
