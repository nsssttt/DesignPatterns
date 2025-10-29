from .programmer import Programmer


class SeniorProgrammer(Programmer):
    def get_level(self) -> str:
        return "Senior"

    def get_salary(self) -> float:
        return 4500.0

    def get_skills(self) -> list:
        return [
            "Expert programming",
            "Architecture design",
            "Mentorship",
            "Code Review (expert level)",
            "Performance optimization",
            "Complex systems development",
            "DevOps practices",
            "Technical debt management",
            "Design patterns"
        ]

    def work(self) -> str:
        return (f"{self._name} ({self.get_level()}) performs expert tasks: "
                f"system architecture design, mentoring junior/middle developers, "
                f"solving complex technical problems, code review, "
                f"optimizing performance of critical components.")
