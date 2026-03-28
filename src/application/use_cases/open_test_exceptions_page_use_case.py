from src.domain.interfaces.test_exceptions_page_port import TestExceptionsPagePort


class OpenTestExceptionsPageUseCase:

    def __init__(self, page: TestExceptionsPagePort):
        self.page = page

    def execute(self):
        self.page.go_to_test_exceptions()