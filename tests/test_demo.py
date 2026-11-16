from playwright.sync_api import Page, expect
import re

URL = "https://qaplayground.com/"
URL2 = "https://qaplayground.com/auth/sign-in"
URL3 = "https://qaplayground.com/practice"
URL4 = "https://testautomationpractice.blogspot.com"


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


# uv run pytest -v -s tests/test_demo.py::test_dynamic_button --headed
def test_click_dynamic_button_with_builtin_locators(page: Page):
    page.goto(URL4)
    dynamic_button = page.get_by_role(
        "button", name=re.compile(r"\b(?:start|stop)\b", re.IGNORECASE)
    )
    for i in range(5):
        dynamic_button.click()
        page.wait_for_timeout(1000)
    page.wait_for_timeout(1000)
