from playwright.sync_api import Page, expect

def test_tasks_count(page:Page):
    page.goto("https://demo.playwright.dev/todomvc")

    input_text = page.get_by_placeholder("What needs to be done?")

    input_text.fill("Learn Python")
    
    input_text.press("Enter")
    
    input_text = page.get_by_placeholder("What needs to be done?")
        
    input_text.fill("Learn Playwright")
        
    input_text.press("Enter")

    input_text = page.get_by_placeholder("What needs to be done?")

    input_text.fill("Learn Pytest")

    input_text.press("Enter")


    checkbox = page.get_by_role("checkbox", name="Toggle Todo")

    expect(checkbox).to_have_count(3)
