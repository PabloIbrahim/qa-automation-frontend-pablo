from behave import when, then

from src.application.use_cases.navigate_to_practice_use_case import NavigateToPracticeUseCase
from src.application.use_cases.open_test_login_page_use_case import OpenTestLoginPageUseCase
from src.application.use_cases.verify_login_page_loaded_use_case import VerifyLoginPageLoadedUseCase


@given("el usuario accede a la sección Practice")
@when("el usuario accede a la sección Practice")
def step_go_to_practice(context):
    context.navigate_to_practice_use_case.execute()

@when("selecciona la opción Test Login Page")
def step_go_to_test_login(context):
    context.open_test_login_page_use_case.execute()


@then("se visualiza nuevamente la página de login")
def step_verify_login_page(context):
    result = context.verify_login_page_loaded_use_case.execute()

    assert result["login_page_loaded"], \
        "No se visualiza la página de login."
