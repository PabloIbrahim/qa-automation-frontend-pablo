from abc import ABC, abstractmethod


class PracticePagePort(ABC):

    @abstractmethod
    def go_to_practice(self) -> None:
        pass

    @abstractmethod
    def go_to_test_login(self) -> None:
        pass

    @abstractmethod
    def is_login_page_loaded(self) -> bool:
        pass
