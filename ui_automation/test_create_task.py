from playwright.sync_api import Page,expect

def test_create_task(page: Page):
    page.goto("https://demo.playwright.dev/todomvc")

    input_text = page.get_by_placeholder("What needs to be done?")

    input_text.fill("Learn Playwright")

    input_text.press("Enter")

    element = page.get_by_text("Learn Playwright")

    expect(element).to_be_visible()

