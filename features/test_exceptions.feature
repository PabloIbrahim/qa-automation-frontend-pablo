Feature: Gestión de filas en Test Exceptions

  Scenario: Agregar y guardar filas correctamente
    Given el usuario abre la pantalla de login
    And inicia sesión con credenciales válidas
    And el usuario accede a la sección Practice
    When selecciona la opción Test Exceptions

    When edita la fila 1 con el valor "Milanesa"
    Then se muestra el mensaje "Row 1 was saved"

    When agrega una nueva fila
    And edita la fila 2 con el valor "Empanadas"
    Then se muestra el mensaje "Row 2 was saved"


