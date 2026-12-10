import requests
import pytest


def test_posts_have_existing_users(users_data, posts_data):

    user_ids = [user["id"] for user in users_data]

    for post in posts_data:
        assert post["userId"] in user_ids