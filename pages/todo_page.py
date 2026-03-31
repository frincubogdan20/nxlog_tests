from playwright.sync_api import Page


class TodoPage:
    URL = "https://demo.playwright.dev/todomvc/#/"

    def __init__(self, page: Page):
        self.page = page
        self.input_box = page.locator(".new-todo")
        self.todo_items = page.locator(".todo-list li")

    def navigate(self):
        self.page.goto(self.URL)

    def add_todo(self, text: str):
        self.input_box.fill(text)
        self.input_box.press("Enter")

    def get_items(self):
        return self.todo_items

    def get_item_by_index(self, index: int):
        return self.todo_items.nth(index)

    def mark_completed(self, index: int):
        self.get_item_by_index(index).locator(".toggle").check()

    def delete_item(self, index: int):
        item = self.get_item_by_index(index)
        item.hover()
        item.locator(".destroy").click()

    def filter_active(self):
        self.page.get_by_role("link", name="Active").click()

    def filter_completed(self):
        self.page.get_by_role("link", name="Completed").click()
