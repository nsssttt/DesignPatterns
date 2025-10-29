from .programmer import Programmer


class JuniorProgrammer(Programmer):
    def get_level(self) -> str:
        return "Junior"

    def get_salary(self) -> float:
        return 1000.0

    def get_skills(self) -> list:
        return [
            "Basic programming",
            "Git",
            "Reading documentation",
            "Debugging simple code"
        ]

    def work(self) -> str:
        return (f"{self._name} ({self.get_level()}) performs simple tasks: "
                f"bug fixing, writing simple functions, "
                f"testing code under supervision of senior colleagues.")
