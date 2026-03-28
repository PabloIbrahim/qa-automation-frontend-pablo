from abc import ABC, abstractmethod


class TestExceptionsPagePort(ABC):

    @abstractmethod
    def go_to_test_exceptions(self) -> None:
        pass

    @abstractmethod
    def edit_row(self, row: int, value: str) -> None:
        pass

    @abstractmethod
    def add_row(self) -> None:
        pass

    @abstractmethod
    def get_message(self) -> str:
        pass

    @abstractmethod
    def is_page_loaded(self) -> bool:
        pass