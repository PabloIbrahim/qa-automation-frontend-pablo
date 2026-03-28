from src.domain.interfaces.test_exceptions_page_port import TestExceptionsPagePort


class VerifyMessageUseCase:

    def __init__(self, page: TestExceptionsPagePort):
        self.page = page

    def execute(self) -> dict:
        return {
            "message": self.page.get_message()
        }