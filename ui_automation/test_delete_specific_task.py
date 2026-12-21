from playwright.sync_api import Page,expect


tasks = [
    "Learn Python",
    "Learn Playwright",
    "Learn Pytest"
]

def test_delete_specific_task(page:Page):
    page.goto("https://demo.playwright.dev/todomvc")

    input_text = page.get_by_placeholder("What needs to be done?")

    for task in tasks:
        input_text.fill(task)
        input_text.press("Enter")

    checkbox = page.get_by_role("checkbox", name="Toggle Todo")

    expect(checkbox).to_have_count(len(tasks))

    element = page.get_by_text("Learn Playwright")

    element.hover()

    delete_button = page.locator(".destroy")
    
    delete_button.nth(1).click()

    expect(element).not_to_be_visible()


    expect(checkbox).to_have_count(len(tasks)-1)


    expect(page.get_by_text("Learn Python")).to_be_visible()
    expect(page.get_by_text("Learn Pytest")).to_be_visible()