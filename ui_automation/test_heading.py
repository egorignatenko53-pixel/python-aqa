from playwright.sync_api import Page, expect


def test_heading(page: Page):
    page.goto("https://demo.playwright.dev/todomvc/")

    heading = page.get_by_role("heading", name="todos")

    expect(heading).to_be_visible()

