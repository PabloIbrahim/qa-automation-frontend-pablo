from src.domain.interfaces.test_exceptions_page_port import TestExceptionsPagePort


class EditRowUseCase:

    def __init__(self, page: TestExceptionsPagePort):
        self.page = page

    def execute(self, row: int, value: str):
        self.page.edit_row(row, value)