from .programmer import Programmer


class TeamLead(Programmer):
    def get_level(self) -> str:
        return "Team Lead"

    def get_salary(self) -> float:
        return 6000.0

    def get_skills(self) -> list:
        return [
            "Expert programming",
            "Team management",
            "Sprint planning",
            "Technical leadership",
            "Mentoring all levels",
            "Project management",
            "Stakeholder communication",
            "Technical decision making",
            "Task distribution",
            "Time estimation"
        ]

    def work(self) -> str:
        return (f"{self._name} ({self.get_level()}) manages the team: "
                f"sprint planning, distributing tasks among developers, "
                f"technical leadership, team mentoring, "
                f"communication with management and clients, "
                f"making key technical decisions.")
