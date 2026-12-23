from playwright.sync_api import Page,expect
import pytest

@pytest.mark.parametrize("task_text",[""," ","   ","     "],ids=["empty_string","one_space","three_spaces","five_spaces"])
def test_invalid_tasks(page:Page,task_text):
    page.goto("https://demo.playwright.dev/todomvc")

    input_text = page.get_by_placeholder("What needs to be done?")

    input_text.fill(task_text)

    input_text.press("Enter")

    checkbox = page.get_by_role("checkbox",name="Toggle Todo")

    expect(checkbox).to_have_count(0)