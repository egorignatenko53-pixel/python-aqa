from playwright.sync_api import Page,expect


def test_complete_task(page:Page):
    page.goto("https://demo.playwright.dev/todomvc")

    input_text = page.get_by_placeholder("What needs to be done?")
    
    input_text.fill("Learn Playwright")
    
    input_text.press("Enter")

    checbox = page.get_by_role("checkbox",name="Toggle Todo")

    checbox.check()

    expect(checbox).to_be_checked()