from .programmer import Programmer


class MiddleProgrammer(Programmer):
    def get_level(self) -> str:
        return "Middle"

    def get_salary(self) -> float:
        return 2500.0

    def get_skills(self) -> list:
        return [
            "Досвідчене програмування",
            "Git (розширені можливості)",
            "Архітектура додатків",
            "Code Review",
            "Рефакторинг",
            "Написання тестів",
            "Робота з базами даних"
        ]

    def work(self) -> str:
        return (f"{self._name} ({self.get_level()}) виконує складні завдання: "
                f"розробка нових функцій, оптимізація коду, "
                f"код-рев'ю для джуніорів, участь у плануванні архітектури.")
