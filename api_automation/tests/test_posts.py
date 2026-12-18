import requests
from utils.assertions import check_status, check_count
from test_data.posts_data import POST_ID, EXPECTED_POSTS_COUNT ,INVALID_POST_ID


def test_posts(posts_api):
    response = posts_api.get_posts()

    check_status(response, 200)


    data = response.json()
    
    check_count(data,EXPECTED_POSTS_COUNT)



def test_post(posts_api):
    response = posts_api.get_post(POST_ID)

    check_status(response,200)

    data = response.json()

    assert data["id"] == POST_ID


def test_invalid_post(posts_api):
    response = posts_api.get_post(INVALID_POST_ID)

    check_status(response, 404)

    data = response.json()

    assert data == {}
