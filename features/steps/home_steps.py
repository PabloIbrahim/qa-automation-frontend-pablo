from behave import given, when, then

from src.application.use_cases.verify_home_page_use_case import VerifyHomePageUseCase


@when("el usuario se encuentra en la página Home")
def step_user_is_on_home(context):
    context.verify_home_page_use_case = VerifyHomePageUseCase(context.home_page)


@then("se visualiza el mensaje de bienvenida en Home")
def step_verify_home(context):
    result = context.verify_home_page_use_case.execute()

    assert result["home_loaded"], \
        "La página Home no cargó correctamente."

    assert result["welcome_message_visible"], \
        "El mensaje de bienvenida no es visible."

    assert result["welcome_message_text"] == "Logged In Successfully", \
        f"Texto incorrecto: {result['welcome_message_text']}"