from playwright.sync_api import expect, Page

TEXT_TO_ENTER = "Hello, world!"


def test_textbox(page: Page) -> None:
    # Locate textbox
    page.goto("https://qaplayground.com/practice/input-fields")
    page.get_by_test_id("input-movie-name").fill("Hello, world!")

    # Click "Submit" button
    page.get_by_test_id("btn-submit-movie").click()

    # Check content of verifier field
    expect(page.get_by_test_id("result-s01")).to_have_text(
        "You entered: " + TEXT_TO_ENTER
    )
