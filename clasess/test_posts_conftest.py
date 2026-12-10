def test_user_count(posts_data):
    assert len(posts_data) == 100

def test_check(posts_data):
    for user in posts_data:
        assert "id" in user