from software_company import SoftwareCompany


def print_separator(title: str = ""):
    if title:
        print(f"\n{'=' * 30} {title} {'=' * 30}")
    else:
        print("=" * 70)


def main():
    print_separator("СИСТЕМА УПРАВЛІННЯ СОФТВЕРНОЮ КОМПАНІЄЮ")
    print("Використовується креаційний патерн: Factory Method")
    print_separator()

    company = SoftwareCompany("TechSolutions Ukraine")
    print(f"\nСтворено компанію: {company._name}")

    print_separator("ЕТАП 1: НАЙМ ПРОГРАМІСТІВ")

    company.hire_programmer("junior", "Oleksiy Koval", "Python")
    company.hire_programmer("junior", "Maria Petrenko", "JavaScript")
    company.hire_programmer("middle", "Igor Sydorenko", "Java")
    company.hire_programmer("middle", "Anna Shevchenko", "Python")
    company.hire_programmer("senior", "Volodymyr Bondarenko", "Python")
    company.hire_programmer("senior", "Tetiana Melnyk", "DevOps")
    company.hire_programmer("lead", "Sergiy Tymoshenko", "Full Stack")

    print_separator("ЕТАП 2: ІНФОРМАЦІЯ ПРО КОМАНДУ")
    print(company.get_team_info())

    print_separator("ЕТАП 3: ДЕТАЛЬНА ІНФОРМАЦІЯ")
    print(company.get_detailed_team_info())

    print_separator("ЕТАП 4: СТАТИСТИКА ЗАРПЛАТ")
    stats = company.get_salary_statistics()
    print(f"\nЗагальний фонд: ${stats['total']:,.2f}")
    print(f"Середня зарплата: ${stats['average']:,.2f}")
    print(f"Мінімальна зарплата: ${stats['min']:,.2f}")
    print(f"Максимальна зарплата: ${stats['max']:,.2f}")

    print_separator("ЕТАП 5: РОБОЧИЙ ПРОЦЕС")
    print(company.show_work_process())

    print_separator("ЕТАП 6: СТАТИСТИКА ЗА РІВНЯМИ")
    levels = ['junior', 'middle', 'senior', 'team lead']
    for level in levels:
        programmers = company.get_programmers_by_level(level)
        print(f"{level.capitalize()}: {len(programmers)} програмістів")

    print_separator("ЕТАП 7: ЗВІЛЬНЕННЯ ПРОГРАМІСТА")
    junior_programmers = company.get_programmers_by_level('junior')
    if junior_programmers:
        company.fire_programmer(junior_programmers[0])
        print(f"\nПоточна кількість програмістів: {company.get_programmers_count()}")

    print_separator("ДЕМОНСТРАЦІЯ ЗАВЕРШЕНА")
    print(f"\nФінальний стан компанії: {company}")
    print("\nПатерн Factory Method успішно продемонстровано!")
    print("Переваги:")
    print("  ✓ Спрощує створення різних типів об'єктів")
    print("  ✓ Централізована логіка створення")
    print("  ✓ Легко додавати нові типи програмістів")
    print("  ✓ Дотримується принципу Open/Closed (SOLID)")
    print_separator()


if __name__ == "__main__":
    main()
