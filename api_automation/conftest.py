import pytest
from config import BASE_URL
from api.users_api import UsersApi
from api.posts_api import PostsApi


@pytest.fixture
def base_url():
    return  BASE_URL




@pytest.fixture
def users_api(base_url):
    client = UsersApi(base_url)
    return client



@pytest.fixture
def posts_api(base_url):
    client = PostsApi(base_url)
    return client
