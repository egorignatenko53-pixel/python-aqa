def check_status(response, expected_status):
    assert response.status_code == expected_status


def check_count(data, expected_count):
    assert len(data) == expected_count