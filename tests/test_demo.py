from playwright.sync_api import Page, expect

URL = "https://qaplayground.com/"


def test_verify_page_url(page: Page):
    page.goto(URL)
    expect(page).to_have_url(URL)
