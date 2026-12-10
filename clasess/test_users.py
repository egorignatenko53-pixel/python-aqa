import requests
import pytest


def test_users_count(users_data):
    assert len(users_data) == 10 


def test_users_fields(users_data):
    for user in users_data:
        assert "id" in user
        assert "email" in user
        assert "name" in user


def test_users_unique_ids(users_data):
    user_ids = [user["id"] for user in users_data]
    assert len(user_ids) == len(set(user_ids))