from playwright.sync_api import Page , expect

def test_filter_tasks(page:Page):
    page.goto("https://demo.playwright.dev/todomvc")

    input_text = page.get_by_placeholder("What needs to be done?")
        
    input_text.fill("Learn Playwright")
        
    input_text.press("Enter")

    checkbox = page.get_by_role("checkbox", name="Toggle Todo")
    checkbox.check()

    button = page.get_by_role("link", name="Active")

    button.click()

    expect(page.get_by_text("Learn Playwright")).not_to_be_visible()