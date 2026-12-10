import requests
import pytest

@pytest.fixture(autouse=True)
def setup():
    print("Подготовка")

    yield 

    print("Завершение")


def test_first():

    assert 2 == 2


def test_second():

    assert 5 == 5