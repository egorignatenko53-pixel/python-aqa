import requests
import pytest


def test_posts(base_url):

    response = requests.get(
        f"{base_url}/posts"
    )

    assert response.status_code == 200