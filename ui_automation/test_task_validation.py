from playwright.sync_api import Page,expect
import pytest

@pytest.mark.parametrize(
    "value,expected",
    [
        ("Learn Python",1),
        ("12345",1),
        ("A",1),
        ("",0),
        ("   ",0),
    ],
    ids=("valid_text","numbers","single_character","empty_string","three_spaces")
)
def test_task_validation(page:Page,value,expected):
    page.goto("https://demo.playwright.dev/todomvc")

    input_text = page.get_by_placeholder("What needs to be done?")

    input_text.fill(value)

    input_text.press("Enter")

    checkbox = page.get_by_role("checkbox",name="Toggle Todo")

    expect(checkbox).to_have_count(expected)

    if expected == 1:
        expect(page.get_by_text(value,exact=True)).to_be_visible()

    