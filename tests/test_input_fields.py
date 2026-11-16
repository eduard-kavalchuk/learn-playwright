from playwright.sync_api import expect, Page
import re

INPUT_TEXT = "Hello, world!"


def test_task_s01(page: Page) -> None:
    # Go to page
    page.goto("https://qaplayground.com/practice/input-fields")

    # Locate and fill textbox with text
    page.get_by_label("Movie name").fill(INPUT_TEXT)

    # Click "Submit" button
    page.get_by_test_id("btn-submit-movie").click()

    # Check content of verifier field
    expect(page.get_by_test_id("result-s01")).to_have_text("You entered: " + INPUT_TEXT)


def test_task_s02(page: Page) -> None:
    page.goto("https://qaplayground.com/practice/input-fields")

    textbox = page.get_by_label("Append text and press Tab")
    text = textbox.input_value() + " " + INPUT_TEXT

    textbox.fill(text)
    textbox.press("Tab")

    expect(page.get_by_test_id("result-s02")).to_have_text("Current value: " + text)


def test_task_s03(page: Page) -> None:
    page.goto("https://qaplayground.com/practice/input-fields")
    input_value = page.get_by_label("Field with a value to read").input_value()
    page.get_by_test_id("btn-read-value").click()
    expect(page.get_by_test_id("result-s03")).to_have_text("Value: " + input_value)


def test_task_s04(page: Page) -> None:
    page.goto("https://qaplayground.com/practice/input-fields")
    page.get_by_label("Field to clear").clear()
    page.get_by_test_id("btn-clear-field").click()
    expect(page.get_by_test_id("result-s04")).to_have_text(re.compile("Field cleared"))


def test_task_s05(page: Page):
    page.goto("https://qaplayground.com/practice/input-fields")
    expect(page.get_by_label("Disabled input")).to_be_disabled()


def test_task_s06(page: Page):
    page.goto("https://qaplayground.com/practice/input-fields")
    expect(page.get_by_label("Readonly input")).to_be_editable(editable=False)
