class TestExceptionsPage:

    def __init__(self, page):
        self.page = page

    # =========================
    # NAVEGACIÓN
    # =========================
    def go_to_test_exceptions(self) -> None:
        self.page.goto("https://practicetestautomation.com/practice-test-exceptions/")

    # =========================
    # SELECTORES
    # =========================
    def input_field(self, row: int):
        return f"#row{row} input"

    def edit_button(self, row: int):
        return f"#row{row} button[id='edit_btn']"

    def save_button(self, row: int):
        return f"#row{row} button[id='save_btn']"

    def add_button(self):
        return "#add_btn"

    def message(self):
        return "#confirmation"

    # =========================
    # ACCIONES
    # =========================
    def edit_row(self, row: int, value: str) -> None:

        if row == 1:
            self.page.locator(self.edit_button(row)).click()

        self.page.wait_for_selector(self.input_field(row))
        self.page.locator(self.input_field(row)).fill(value)
        self.page.locator(self.save_button(row)).click()

    def add_row(self) -> None:
        self.page.locator(self.add_button()).click()

    def get_message(self) -> str:
        self.page.wait_for_selector(self.message(), state="visible")
        return self.page.locator(self.message()).inner_text()