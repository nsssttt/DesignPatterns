from typing import List, Dict
from software_company.programmers import Programmer
from software_company.factory import ProgrammerFactory


class SoftwareCompany:
    def __init__(self, name: str):
        self._name = name
        self._programmers: List[Programmer] = []
        self._factory = ProgrammerFactory()

    def hire_programmer(self, level: str, name: str, specialization: str) -> Programmer:
        programmer = self._factory.create_programmer(level, name, specialization)
        self._programmers.append(programmer)
        print(f"✓ Найнято: {programmer}")
        return programmer

    def fire_programmer(self, programmer: Programmer) -> bool:
        if programmer in self._programmers:
            self._programmers.remove(programmer)
            print(f"✗ Звільнено: {programmer}")
            return True
        return False

    def get_team_info(self) -> str:
        if not self._programmers:
            return f"Компанія '{self._name}' ще не має жодного програміста."

        info = [f"\n{'=' * 60}"]
        info.append(f"Компанія: {self._name}")
        info.append(f"Кількість програмістів: {len(self._programmers)}")
        info.append(f"{'=' * 60}\n")

        for i, programmer in enumerate(self._programmers, 1):
            info.append(f"[{i}] {programmer}")

        return '\n'.join(info)

    def get_detailed_team_info(self) -> str:
        if not self._programmers:
            return f"Компанія '{self._name}' ще не має жодного програміста."

        info = [f"\n{'=' * 60}"]
        info.append(f"Компанія: {self._name}")
        info.append(f"{'=' * 60}\n")

        for i, programmer in enumerate(self._programmers, 1):
            info.append(f"[{i}] {'-' * 58}")
            info.append(programmer.get_info())
            info.append(f"{'-' * 58}\n")

        return '\n'.join(info)

    def get_salary_statistics(self) -> Dict[str, float]:
        if not self._programmers:
            return {
                'total': 0.0,
                'average': 0.0,
                'min': 0.0,
                'max': 0.0
            }

        salaries = [p._salary for p in self._programmers]
        return {
            'total': sum(salaries),
            'average': sum(salaries) / len(salaries),
            'min': min(salaries),
            'max': max(salaries)
        }

    def show_work_process(self) -> str:
        if not self._programmers:
            return "Немає програмістів для роботи."

        info = [f"\n{'=' * 60}"]
        info.append(f"Робочий процес у '{self._name}':")
        info.append(f"{'=' * 60}\n")

        for programmer in self._programmers:
            info.append(f"• {programmer.work()}\n")

        return '\n'.join(info)

    def get_programmers_by_level(self, level: str) -> List[Programmer]:
        return [p for p in self._programmers if p.get_level().lower() == level.lower()]

    def get_programmers_count(self) -> int:
        return len(self._programmers)

    def __str__(self) -> str:
        return f"SoftwareCompany('{self._name}', {len(self._programmers)} programmers)"

    def __repr__(self) -> str:
        return f"<SoftwareCompany: {self._name}, programmers={len(self._programmers)}>"
