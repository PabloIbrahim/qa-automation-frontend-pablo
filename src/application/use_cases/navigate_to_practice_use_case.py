from src.domain.interfaces.practice_page_port import PracticePagePort


class NavigateToPracticeUseCase:

    def __init__(self, practice_page: PracticePagePort):
        self.practice_page = practice_page

    def execute(self) -> None:
        self.practice_page.go_to_practice()
