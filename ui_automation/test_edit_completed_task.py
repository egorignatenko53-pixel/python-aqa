from playwright.sync_api import Page,expect

def test_edit_completed_task(page:Page):
    page.goto("https://demo.playwright.dev/todomvc")

    input_text = page.get_by_placeholder("What needs to be done?")

    input_text.fill("Learn Python")

    input_text.press("Enter")

    checkbox = page.get_by_role("checkbox", name="Toggle Todo")

    checkbox.click()

    expect(checkbox).to_be_checked()

    input_text_new = page.get_by_text("Learn Python")

    input_text_new.dblclick()

    edit_input = page.locator("input.edit")

    edit_input.fill("Learn Python Advanced")

    edit_input.press("Enter")

    expect(page.get_by_text("Learn Python Advanced",exact=True)).to_be_visible()

    expect(page.get_by_text("Learn Python",exact=True)).not_to_be_visible()

    expect(checkbox).to_be_checked()