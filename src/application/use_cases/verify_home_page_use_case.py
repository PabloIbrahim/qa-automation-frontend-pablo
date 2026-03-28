from src.domain.interfaces.home_page_port import HomePagePort


class VerifyHomePageUseCase:
    """
    Caso de uso encargado de verificar la página Home.
    """

    def __init__(self, home_page: HomePagePort):
        self.home_page = home_page

    def execute(self) -> dict:
        """
        Obtiene el estado actual de la página Home.
        """

        return {
            "home_loaded": self.home_page.is_home_page_loaded(),
            "welcome_message_visible": self.home_page.is_welcome_message_visible(),
            "welcome_message_text": self.home_page.get_welcome_message()
        }