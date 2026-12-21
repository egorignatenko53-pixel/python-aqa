from playwright.sync_api import Page,expect



tasks = [
    "Learn Python",
    "Learn Playwright",
    "Learn Pytest",
    "Learn SQL",
    "Learn Git"
]

def test_task_index(page:Page):
    page.goto("https://demo.playwright.dev/todomvc")

    input_text = page.get_by_placeholder("What needs to be done?")
    
    for task in tasks:
        input_text.fill(task)
        input_text.press("Enter")
    
    checkbox = page.get_by_role("checkbox", name="Toggle Todo")

    checkbox.nth(2).check()

    expect(checkbox.nth(2)).to_be_checked()
    expect(checkbox.nth(0)).not_to_be_checked()

