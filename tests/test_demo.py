from playwright.sync_api import Page, expect

URL = "https://qaplayground.com/"
URL2 = "https://qaplayground.com/auth/sign-in"
URL3 = "https://qaplayground.com/practice"


def test_verify_page_url(page: Page):
    page.goto(URL)
    expect(page).to_have_url(URL)


def test_verify_title(page: Page):
    page.goto(URL)
    expect(page).to_have_title(
        "QA Playground — Practice Selenium, Playwright & Cypress"
    )


def test_verify_locators(page: Page):
    page.goto(URL)
    expect(page.get_by_alt_text("QA Playground logo")).to_be_visible
    expect(page.get_by_label("Switch to dark mode")).to_be_visible
    expect(page.get_by_text("Start Practicing Free")).to_be_visible
    expect(page.get_by_title("Feedback")).to_be_visible

    page.goto(URL2)
    expect(page.get_by_placeholder("you@example.com")).to_be_visible

    page.goto(URL3)
    expect(page.get_by_test_id("new-practice-card-modals")).to_be_visible
