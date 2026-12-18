from playwright.sync_api import Page , expect

def test_input(page: Page):
    page.goto("https://demo.playwright.dev/todomvc")
              
    input_name = page.get_by_placeholder("What needs to be done?")

    input_name.fill("Learn Playwright")

    expect(input_name).to_have_value("Learn Playwright")