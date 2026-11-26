import pytest

@pytest.mark.parametrize(
    "status_code, expected",
    [
        (200, True),
        (201,True),
        (400,False),
        (404,False),
        (500,False)
    ]
)

def test_status_code(status_code,expected):
    result = status_code == 200 or status_code == 201

    assert result == expected