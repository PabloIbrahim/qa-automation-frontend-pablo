from src.infrastructure.playwright.pages.base_page import BasePage
from src.domain.interfaces.home_page_port import HomePagePort


class HomePage(BasePage, HomePagePort):
    """
    Implementación de la página Home usando Playwright.
    """

    # SELECTORES (reutilizables)
    WELCOME_MESSAGE = ".post-title"
    LOGOUT_BUTTON = "text=Log out"

    def is_home_page_loaded(self) -> bool:
        """
        La página Home se considera cargada si el botón logout es visible.
        """
        return self.is_visible(self.LOGOUT_BUTTON)

    def is_welcome_message_visible(self) -> bool:
        """
        Verifica si el mensaje de bienvenida está visible.
        """
        return self.is_visible(self.WELCOME_MESSAGE)

    def get_welcome_message(self) -> str:
        """
        Obtiene el texto del mensaje de bienvenida.
        """
        return self.get_text(self.WELCOME_MESSAGE)