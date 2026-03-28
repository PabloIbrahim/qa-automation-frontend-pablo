from src.infrastructure.playwright.pages.base_page import BasePage
from src.domain.interfaces.practice_page_port import PracticePagePort


class PracticePage(BasePage, PracticePagePort):

    # SELECTORES
    PRACTICE_MENU = "a[href='https://practicetestautomation.com/practice/']"
    TEST_LOGIN_LINK = "text=Test Login Page"
    LOGIN_INPUT = "#username"

    def go_to_practice(self) -> None:
        self.click(self.PRACTICE_MENU)

    def go_to_test_login(self) -> None:
        self.click(self.TEST_LOGIN_LINK)

    def is_login_page_loaded(self) -> bool:
        return self.is_visible(self.LOGIN_INPUT)
