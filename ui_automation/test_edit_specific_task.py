from playwright.sync_api import Page,expect


tasks = [
    "Learn Python",
    "Learn Playwright",
    "Learn SQL"
]

def test_edit_specific_task(page:Page):
    page.goto("https://demo.playwright.dev/todomvc")

    input_text = page.get_by_placeholder("What needs to be done?")

    for task in tasks:
        input_text.fill(task)
        input_text.press("Enter")

    checkbox = page.get_by_role("checkbox", name="Toggle Todo")

    expect(checkbox).to_have_count(len(tasks)) 

    input_new_text = page.get_by_text("Learn Playwright")

    input_new_text.dblclick()

    edit_input = page.locator("input.edit:visible")

    edit_input.fill("Learn Playwright Advanced")

    edit_input.press("Enter")

    expect(page.get_by_text("Learn Playwright Advanced",exact=True)).to_be_visible()

    expect(page.get_by_text("Learn Playwright",exact=True)).not_to_be_visible()

    expect(page.get_by_text("Learn Python",exact=True)).to_be_visible()

    expect(page.get_by_text("Learn SQL",exact=True)).to_be_visible()

    expect(checkbox).to_have_count(len(tasks))