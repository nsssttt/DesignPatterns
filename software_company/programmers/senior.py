from .programmer import Programmer


class SeniorProgrammer(Programmer):
    def get_level(self) -> str:
        return "Senior"

    def get_salary(self) -> float:
        return 4500.0

    def get_skills(self) -> list:
        return [
            "Експертне програмування",
            "Проектування архітектури",
            "Менторство",
            "Code Review (експертний рівень)",
            "Оптимізація продуктивності",
            "Розробка складних систем",
            "DevOps практики",
            "Управління технічним боргом",
            "Патерни проектування"
        ]

    def work(self) -> str:
        return (f"{self._name} ({self.get_level()}) виконує експертні завдання: "
                f"проектування архітектури системи, менторство junior/middle розробників, "
                f"вирішення складних технічних проблем, код-рев'ю, "
                f"оптимізація продуктивності критичних компонентів.")
