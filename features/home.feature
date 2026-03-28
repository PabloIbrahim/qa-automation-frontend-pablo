Feature: Home

  Como usuario autenticado
  Quiero visualizar la página Home
  Para confirmar que el login fue exitoso

  Scenario: Visualización correcta de la página Home
    Given el usuario abre la pantalla de login
    And inicia sesión con credenciales válidas
    When el usuario se encuentra en la página Home
    Then se visualiza el mensaje de bienvenida en Home