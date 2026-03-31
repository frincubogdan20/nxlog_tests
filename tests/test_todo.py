from playwright.sync_api import expect

def test_add_english_todo(todo_page):
    todo_page.add_todo("Buy milk")

    expect(todo_page.get_items()).to_have_count(1)
    expect(todo_page.get_items().first).to_contain_text("Buy milk")


def test_add_non_english_todo(todo_page):
    todo_page.add_todo("Cumpără pâine")

    expect(todo_page.get_items()).to_have_count(1)
    expect(todo_page.get_items().first).to_contain_text("Cumpără pâine")


def test_add_numeric_todo(todo_page):
    todo_page.add_todo("Task 123")

    expect(todo_page.get_items()).to_have_count(1)
    expect(todo_page.get_items().first).to_contain_text("Task 123")


def test_delete_todo(todo_page):
    todo_page.add_todo("Delete me")

    todo_page.delete_item(0)

    expect(todo_page.get_items()).to_have_count(0)


def test_active_filter(todo_page):
    todo_page.add_todo("Active task")
    todo_page.add_todo("Completed task")
    todo_page.mark_completed(1)
    todo_page.filter_active()

    items = todo_page.get_items()
    expect(items).to_have_count(1)
    expect(items.first).to_contain_text("Active task")

    todo_page.filter_completed()
    items = todo_page.get_items()
    expect(items).to_have_count(1)
    expect(items.first).to_contain_text("Completed task")
