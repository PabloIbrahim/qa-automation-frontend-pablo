from behave import given, when, then

@given('selecciona la opción Test Exceptions')
@when('selecciona la opción Test Exceptions')
def step_open_test_exceptions(context):
    context.open_test_exceptions_use_case.execute()


@when('edita la fila {row:d} con el valor "{value}"')
def step_edit_row(context, row, value):
    context.edit_row_use_case.execute(row, value)


@when("agrega una nueva fila")
def step_add_row(context):
    context.add_row_use_case.execute()


@then('se muestra el mensaje "{expected_message}"')
def step_verify_message(context, expected_message):
    result = context.verify_message_use_case.execute()

    assert expected_message in result["message"]
