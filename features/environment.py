from src.infrastructure.playwright.browser.browser_manager import BrowserManager
from src.infrastructure.playwright.pages.login_page import LoginPage
from src.application.use_cases.open_login_page_use_case import OpenLoginPageUseCase
from src.application.use_cases.login_with_credentials_use_case import LoginWithCredentialsUseCase
from src.application.use_cases.verify_successful_login_use_case import VerifySuccessfulLoginUseCase
from src.infrastructure.playwright.pages.home_page import HomePage
from src.application.use_cases.verify_home_page_use_case import VerifyHomePageUseCase
from src.infrastructure.playwright.pages.practice_page import PracticePage
from src.application.use_cases.navigate_to_practice_use_case import NavigateToPracticeUseCase
from src.application.use_cases.open_test_login_page_use_case import OpenTestLoginPageUseCase
from src.application.use_cases.verify_login_page_loaded_use_case import VerifyLoginPageLoadedUseCase
from src.infrastructure.playwright.pages.practice_page import PracticePage
from src.infrastructure.playwright.pages.test_exceptions_page import TestExceptionsPage

from src.application.use_cases.open_test_exceptions_page_use_case import OpenTestExceptionsPageUseCase
from src.application.use_cases.edit_row_use_case import EditRowUseCase
from src.application.use_cases.add_row_use_case import AddRowUseCase
from src.application.use_cases.verify_message_use_case import VerifyMessageUseCase

def before_scenario(context, scenario):
    context.browser_manager = BrowserManager()
    page = context.browser_manager.start()

    login_page = LoginPage(page)

    context.open_login_page_use_case = OpenLoginPageUseCase(login_page)
    context.login_with_credentials_use_case = LoginWithCredentialsUseCase(login_page)
    context.verify_successful_login_use_case = VerifySuccessfulLoginUseCase(login_page)

    home_page = HomePage(page)
    context.home_page = home_page

    practice_page = PracticePage(page)

    context.navigate_to_practice_use_case = NavigateToPracticeUseCase(practice_page)
    context.open_test_login_page_use_case = OpenTestLoginPageUseCase(practice_page)
    context.verify_login_page_loaded_use_case = VerifyLoginPageLoadedUseCase(practice_page)

    practice_page = PracticePage(page)
    test_exceptions_page = TestExceptionsPage(page)

    context.open_test_exceptions_use_case = OpenTestExceptionsPageUseCase(test_exceptions_page)
    context.edit_row_use_case = EditRowUseCase(test_exceptions_page)
    context.add_row_use_case = AddRowUseCase(test_exceptions_page)
    context.verify_message_use_case = VerifyMessageUseCase(test_exceptions_page)

def after_scenario(context, scenario):
    context.browser_manager.stop()