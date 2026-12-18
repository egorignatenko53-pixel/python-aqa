from playwright.sync_api import Page,expect

def test_multiple_filters(page:Page):
    page.goto("https://demo.playwright.dev/todomvc")

    input_text = page.get_by_placeholder("What needs to be done?")

    input_text.fill("Learn Python")

    input_text.press("Enter")

    input_text1 = page.get_by_placeholder("What needs to be done?")
    
    input_text1.fill("Learn Playwright")
    
    input_text1.press("Enter")

    checkbox = page.get_by_role("checkbox", name="Toggle Todo").first
    checkbox.check()

    button = page.get_by_role("link", name="Active")

    button.click()

    expect(page.get_by_text("Learn Python")).not_to_be_visible()
    expect(page.get_by_text("Learn Playwright")).to_be_visible()

    button = page.get_by_role("link", name="Completed")

    button.click()

    expect(page.get_by_text("Learn Python")).to_be_visible()
    expect(page.get_by_text("Learn Playwright")).not_to_be_visible()

