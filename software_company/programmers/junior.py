from .programmer import Programmer


class JuniorProgrammer(Programmer):
    def get_level(self) -> str:
        return "Junior"

    def get_salary(self) -> float:
        return 1000.0

    def get_skills(self) -> list:
        return [
            "Базове програмування",
            "Git",
            "Читання документації",
            "Відладка простого коду"
        ]

    def work(self) -> str:
        return (f"{self._name} ({self.get_level()}) виконує прості завдання: "
                f"виправлення багів, написання простих функцій, "
                f"тестування коду під наглядом старших колег.")
