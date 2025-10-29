from typing import Optional
from software_company.programmers import (
    Programmer,
    JuniorProgrammer,
    MiddleProgrammer,
    SeniorProgrammer,
    TeamLead
)


class ProgrammerFactory:
    _programmer_types = {
        'junior': JuniorProgrammer,
        'middle': MiddleProgrammer,
        'senior': SeniorProgrammer,
        'lead': TeamLead,
        'team_lead': TeamLead
    }

    @classmethod
    def create_programmer(cls, level: str, name: str, specialization: str) -> Optional[Programmer]:
        level_lower = level.lower()
        programmer_class = cls._programmer_types.get(level_lower)

        if programmer_class is None:
            available_levels = ', '.join(cls._programmer_types.keys())
            raise ValueError(
                f"Unknown programmer level: '{level}'. "
                f"Available levels: {available_levels}"
            )

        return programmer_class(name, specialization)

    @classmethod
    def get_available_levels(cls) -> list:
        return list(cls._programmer_types.keys())

    @classmethod
    def register_programmer_type(cls, level: str, programmer_class: type):
        if not issubclass(programmer_class, Programmer):
            raise TypeError(
                f"Class {programmer_class.__name__} must inherit from Programmer"
            )
        cls._programmer_types[level.lower()] = programmer_class
