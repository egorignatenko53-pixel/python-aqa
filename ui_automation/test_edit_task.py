from playwright.sync_api import Page,expect

def test_edit_task(page:Page):

    page.goto("https://demo.playwright.dev/todomvc")

    input_text = page.get_by_placeholder("What needs to be done?")

    input_text.fill("Learn Python")

    input_text.press("Enter")

    expect(page.get_by_text("Learn Python",exact= True)).to_be_visible()

    input_new_text = page.get_by_text("Learn Python")

    input_new_text.dblclick()

    edit_input = page.locator("input.edit")

    edit_input.fill("Learn Python Advanced")

    edit_input.press("Enter")

    expect(page.get_by_text("Learn Python Advanced", exact=True)).to_be_visible()

    expect(page.get_by_text("Learn Python",exact=True)).not_to_be_visible()