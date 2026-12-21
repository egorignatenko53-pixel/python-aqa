from playwright.sync_api import Page,expect

def test_delete_task(page:Page):
    page.goto("https://demo.playwright.dev/todomvc")

    input_text = page.get_by_placeholder("What needs to be done?")

    input_text.fill("Learn Python")

    input_text.press("Enter")

    element = page.get_by_text("Learn Python")

    expect(element).to_be_visible()

    element.hover()

    delete_button = page.locator(".destroy")

    delete_button.click()

    expect(element).not_to_be_visible()