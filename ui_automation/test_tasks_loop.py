from playwright.sync_api import Page,expect


tasks = [
    "Learn Python",
    "Learn Playwright",
    "Learn Pytest",
    "Learn SQL",
    "Learn Git"
]


def test_tasks_loop(page:Page):
    page.goto("https://demo.playwright.dev/todomvc")

    input_text = page.get_by_placeholder("What needs to be done?")

    for task in tasks:
        input_text.fill(task)
        input_text.press("Enter")

    checkbox = page.get_by_role("checkbox", name="Toggle Todo")

    expect(checkbox).to_have_count(len(tasks)) 
    