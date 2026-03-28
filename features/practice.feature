Feature: Navegación a Test Login Page

  Como usuario
  Quiero acceder a la sección Practice
  Para poder navegar al Test Login Page

  Scenario: Navegar desde Practice hacia Test Login Page
    Given el usuario abre la pantalla de login
    And inicia sesión con credenciales válidas
    When el usuario accede a la sección Practice
    And selecciona la opción Test Login Page
    Then se visualiza nuevamente la página de login
