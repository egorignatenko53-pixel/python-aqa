from utils.assertions import check_status, check_count
from api.users_api import get_users, get_user, get_user_posts
from test_data.users_data import (
    USER_ID,
    EXPECTED_USERS_COUNT,
    EXPECTED_POSTS_COUNT
)


def test_users(base_url):
    response = get_users(base_url)

    check_status(response, 200)

    data = response.json()

    check_count(data,EXPECTED_USERS_COUNT)



def test_user(base_url):
    response = get_user(base_url,USER_ID)

    check_status(response, 200)

    data = response.json()

    assert data["id"] == USER_ID



def test_user_posts(base_url):
    response = get_user_posts(base_url,USER_ID)

    check_status(response, 200) 

    data = response.json()

    check_count(data,EXPECTED_POSTS_COUNT)

    for post in data:
        
        assert post["userId"] == USER_ID