from src.domain.interfaces.practice_page_port import PracticePagePort


class VerifyLoginPageLoadedUseCase:

    def __init__(self, practice_page: PracticePagePort):
        self.practice_page = practice_page

    def execute(self) -> dict:
        return {
            "login_page_loaded": self.practice_page.is_login_page_loaded()
        }
