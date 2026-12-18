from utils.assertions import check_status, check_count
from test_data.users_data import (
    USER_ID,
    EXPECTED_USERS_COUNT,
    EXPECTED_POSTS_COUNT
)


def test_users(users_api):
    response = users_api.get_users()

    check_status(response, 200)

    data = response.json()

    check_count(data,EXPECTED_USERS_COUNT)



def test_user(users_api):
    response = users_api.get_user(USER_ID)

    check_status(response, 200)

    data = response.json()

    assert data["id"] == USER_ID



def test_user_posts(users_api):
    response = users_api.get_user_posts(USER_ID)

    check_status(response, 200) 

    data = response.json()

    check_count(data,EXPECTED_POSTS_COUNT)

    for post in data:
        
        assert post["userId"] == USER_ID