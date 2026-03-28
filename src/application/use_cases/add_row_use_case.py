from src.domain.interfaces.test_exceptions_page_port import TestExceptionsPagePort


class AddRowUseCase:

    def __init__(self, page: TestExceptionsPagePort):
        self.page = page

    def execute(self):
        self.page.add_row()