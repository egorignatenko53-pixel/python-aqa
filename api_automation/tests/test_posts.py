import requests
from utils.assertions import check_status, check_count
from api.posts_api import get_posts, get_post
from test_data.posts_data import POST_ID, EXPECTED_POSTS_COUNT ,INVALID_POST_ID


def test_posts(base_url):

    response = get_posts(base_url)

    check_status(response, 200)


    data = response.json()
    
    check_count(data,EXPECTED_POSTS_COUNT)



def test_post(base_url):
    response = get_post(base_url, POST_ID) 

    check_status(response,200)

    data = response.json()

    assert data["id"] == POST_ID


def test_invalid_post(base_url):
    response =  get_post(base_url,INVALID_POST_ID)

    check_status(response, 404)

    data = response.json()

    assert data == {}
