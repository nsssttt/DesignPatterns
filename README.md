# Компанія по розробці ПЗ

Система управління компанією по розробці програмного забезпечення з використанням **Creational Design Pattern - Factory Method**.

## Опис завдання

Реалізувати систему "Компанія по розробці ПЗ" з наявністю програмістів різного рівня.

## Використаний патерн

**Factory Method (Фабричний метод)** - породжуючий патерн проектування, який визначає загальний інтерфейс для створення об'єктів у суперкласі, дозволяючи підкласам змінювати тип створюваних об'єктів.

### Переваги використання Factory Method:

1. **Спрощення створення об'єктів** - централізована логіка створення
2. **Розширюваність** - легко додавати нові типи програмістів
3. **Інкапсуляція** - логіка створення відокремлена від бізнес-логіки
4. **SOLID принципи** - дотримання принципу Open/Closed

## Структура проєкту

```
DesignPatterns/
├── software_company/
│   ├── __init__.py
│   ├── company.py              # Клас компанії
│   ├── factory/
│   │   ├── __init__.py
│   │   └── programmer_factory.py  # Factory Method pattern
│   └── programmers/
│       ├── __init__.py
│       ├── programmer.py       # Абстрактний базовий клас
│       ├── junior.py          # Junior розробник
│       ├── middle.py          # Middle розробник
│       ├── senior.py          # Senior розробник
│       └── team_lead.py       # Team Lead
├── main.py                    # Демонстраційний код
└── README.md
```

## Класи програмістів

### 1. Junior Programmer
- Зарплата: $1,000
- Навички: базове програмування, Git, читання документації
- Задачі: прості функції, виправлення багів, тестування

### 2. Middle Programmer
- Зарплата: $2,500
- Навички: досвідчене програмування, архітектура, code review, тестування
- Задачі: розробка нових функцій, оптимізація, code review

### 3. Senior Programmer
- Зарплата: $4,500
- Навички: експертне програмування, проектування архітектури, менторство
- Задачі: проектування архітектури, вирішення складних проблем, менторство

### 4. Team Lead
- Зарплата: $6,000
- Навички: управління командою, технічне лідерство, планування
- Задачі: управління командою, планування спринтів, технічні рішення

## Використання

### Запуск демонстрації

```bash
python main.py
```

### Приклад коду

```python
from software_company import SoftwareCompany

# Створення компанії
company = SoftwareCompany("TechSolutions")

# Найм програмістів через Factory Method
company.hire_programmer("junior", "Олексій", "Python")
company.hire_programmer("middle", "Марія", "Java")
company.hire_programmer("senior", "Ігор", "DevOps")
company.hire_programmer("lead", "Анна", "Full Stack")

# Отримання інформації
print(company.get_team_info())
print(company.show_work_process())

# Статистика
stats = company.get_salary_statistics()
print(f"Загальний фонд ОП: ${stats['total']}")
```

## Factory Method Pattern в проєкті

```python
class ProgrammerFactory:
    """Factory для створення програмістів"""

    @classmethod
    def create_programmer(cls, level: str, name: str,
                         specialization: str) -> Programmer:
        """Фабричний метод для створення програміста"""
        # Логіка створення відповідного типу програміста
        ...
```

### Як це працює:

1. **Компанія** використовує **Factory** для створення програмістів
2. **Factory** визначає який клас програміста створити на основі рівня
3. Повертається об'єкт конкретного типу програміста
4. Клієнтський код не залежить від конкретних класів

## Вимоги

- Python 3.11+

## Автор

Система розроблена як навчальний проєкт для демонстрації Creational Design Pattern - Factory Method.