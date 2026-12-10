import requests
import pytest


def test_posts_count(posts_data):
    assert len(posts_data) == 100 


def test_posts_fields(posts_data):
    for user in posts_data:
        assert "id" in user
        assert "userId" in user
        assert "title" in user
        assert "body" in user


def test_posts_unique_ids(posts_data):
    posts_id = [post["id"] for post in posts_data]
    assert len(posts_id) == len(set(posts_id))