from abc import ABC, abstractmethod


class Programmer(ABC):
    def __init__(self, name: str, specialization: str):
        self._name = name
        self._specialization = specialization
        self._level = self.get_level()
        self._salary = self.get_salary()
        self._skills = self.get_skills()

    @abstractmethod
    def get_level(self) -> str:
        pass

    @abstractmethod
    def get_salary(self) -> float:
        pass

    @abstractmethod
    def get_skills(self) -> list:
        pass

    @abstractmethod
    def work(self) -> str:
        pass

    def get_info(self) -> str:
        return (f"Ім'я: {self._name}\n"
                f"Рівень: {self._level}\n"
                f"Спеціалізація: {self._specialization}\n"
                f"Зарплата: ${self._salary}\n"
                f"Навички: {', '.join(self._skills)}")

    def __str__(self) -> str:
        return f"{self._level} {self._name} ({self._specialization})"

    def __repr__(self) -> str:
        return f"<{self.__class__.__name__}: {self._name}>"
