from playwright.sync_api import Page,expect

def test_spaces_task(page:Page):
    page.goto("https://demo.playwright.dev/todomvc")

    input_text = page.get_by_placeholder("What needs to be done?")

    input_text.fill("   ")

    input_text.press("Enter")

    checbox = page.get_by_role("checkbox", name="Toggle Todo")

    expect(checbox).to_have_count(0)