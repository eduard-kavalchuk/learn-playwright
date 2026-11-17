## Installation
```bash
uv init --bare
uv venv
git init
uv add pytest
uv add pytest-playwrigh
uv run playwright install
uv run playwright install-deps
```

## Test Execution
To execute tests in headless mode (without starting a browser):
```bash
uv run pytest -s -v
```

To execute tests with started browser:
```bash
uv run pytest -s -v --headed
```


## Demo web sites for testing
To practice various UI components and complete business processes:\
https://qaplayground.com

Demo website used by [Playwright with Python & Pytest](https://www.youtube.com/watch?v=MXFAHvcqh7I&list=PLUDwpEzHYYLtFprdVOrMLBJcqCJ-gRDYa&index=16) course:\
https://demo.nopcommerce.com/

Some more demo E-commerce web sites:\
https://demowebshop.tricentis.com/
https://testpages.eviltester.com/
https://testpages.eviltester.com/pages/basics/basic-web-page/
https://testautomationpractice.blogspot.com/

To practive how to locate elements, input, click, assertion operations:\
https://demo.playwright.dev/todomvc/

To practice complete end-to-end testing processes, Page Object Model (POM), and login state management:\
https://www.saucedemo.com/

To practice how to locate elements:\
https://nearform.github.io/testing-playground/

To practice various UI elements and pop-ups:\
https://demoqa.com


## Misc
Here is an example of how to execute `test_verify_locators` test from `tests/test_demo.py` file:
```bash
uv run pytest -v -s tests/test_demo.py::test_verify_locators
```

## Test Generation
Run the following command to launch Chrome and then perform actions to be recorded:
```bash
uv run playwright codegen https://url-to-open
```

## To display browser when running tests use `--headed` option:
```bash
uv run pytest -s -v tests/test_qa.py --headed
```

## To insert timeouts during execution:
```python
page.wait_for_timeout(5000)
```


## Notes
Playwright computes the accessible name using the Accessible Name Computation algorithm, which considers, in priority order:
1. aria-labelledby → text of the referenced element(s). Highest priority.
2. aria-label → the attribute's string value.
3. Native host language — for a `<button>`, this is its text content.
4. title attribute — weak fallback.
5. placeholder (for inputs) — last resort.


