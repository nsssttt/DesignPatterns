from .programmer import Programmer


class MiddleProgrammer(Programmer):
    def get_level(self) -> str:
        return "Middle"

    def get_salary(self) -> float:
        return 2500.0

    def get_skills(self) -> list:
        return [
            "Experienced programming",
            "Git (advanced features)",
            "Application architecture",
            "Code Review",
            "Refactoring",
            "Writing tests",
            "Working with databases"
        ]

    def work(self) -> str:
        return (f"{self._name} ({self.get_level()}) performs complex tasks: "
                f"developing new features, code optimization, "
                f"code review for juniors, participating in architecture planning.")
