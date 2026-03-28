from abc import ABC, abstractmethod


class HomePagePort(ABC):
    """
    Interfaz que define el contrato de la página Home.
    """

    @abstractmethod
    def is_home_page_loaded(self) -> bool:
        pass

    @abstractmethod
    def is_welcome_message_visible(self) -> bool:
        pass

    @abstractmethod
    def get_welcome_message(self) -> str:
        pass