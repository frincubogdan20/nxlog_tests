# Playwright TodoMVC Test Automation (Python)

This project contains automated UI tests for the TodoMVC demo application using Playwright (Python) and pytest.
It follows a structured approach using the Page Object Model (POM) pattern for maintainability and clarity.

---

## Project Structure

```
project/
│
├── pages/                # Page Object classes (UI interactions)
│   └── todo_page.py
││
├── tests/                # Test cases
│   └── test_todomvc.py
│
├── conftest.py           # Shared pytest fixtures
└── requirements.txt
```

---

## Requirements

* Python 3.8 or higher
* pip

---

## Installation

1. Create and activate a virtual environment:

```
python -m venv venv
source venv/bin/activate
```

2. Install dependencies:

```
pip install pytest playwright pytest-playwright
```

3. Install Playwright browsers:

```
playwright install
```

---

## Running Tests

Run all tests (headless):

```
pytest -v
```

Run tests in headed mode (visible browser):

```
pytest --headed
```

Run with slow motion for debugging:

```
pytest --headed --slowmo 300
```

---

## Test Coverage

The test suite covers the following scenarios:

* Adding a todo item using English text
* Adding a todo item using non-English characters
* Adding a todo item that includes numbers
* Marking a todo item as completed
* Verifying completed items in the "Completed" view
* Deleting a todo item
* Verifying the "Active" filter shows only active items
* Verifying the "Completed" filter shows only completed items

---

## Design Approach

### Page Object Model

All UI interactions are encapsulated in the page class located in:

```
pages/todo_page.py
```

---

### Fixtures

Shared setup and teardown logic is handled via pytest fixtures in:

```
conftest.py
```

This provides a ready-to-use `todo_page` fixture for all tests.

---

## Application Under Test

https://demo.playwright.dev/todomvc/#/
