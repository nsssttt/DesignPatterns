from software_company import SoftwareCompany


def print_separator(title: str = ""):
    if title:
        print(f"\n{'=' * 30} {title} {'=' * 30}")
    else:
        print("=" * 70)


def main():
    print_separator("SOFTWARE DEVELOPMENT COMPANY MANAGEMENT SYSTEM")
    print("Using Creational Design Pattern: Factory Method")
    print_separator()

    company = SoftwareCompany("TechSolutions Ukraine")
    print(f"\nCreated company: {company._name}")

    print_separator("STAGE 1: HIRING PROGRAMMERS")

    company.hire_programmer("junior", "Oleksiy Koval", "Python")
    company.hire_programmer("junior", "Maria Petrenko", "JavaScript")
    company.hire_programmer("middle", "Igor Sydorenko", "Java")
    company.hire_programmer("middle", "Anna Shevchenko", "Python")
    company.hire_programmer("senior", "Volodymyr Bondarenko", "Python")
    company.hire_programmer("senior", "Tetiana Melnyk", "DevOps")
    company.hire_programmer("lead", "Sergiy Tymoshenko", "Full Stack")

    print_separator("STAGE 2: TEAM INFORMATION")
    print(company.get_team_info())

    print_separator("STAGE 3: DETAILED INFORMATION")
    print(company.get_detailed_team_info())

    print_separator("STAGE 4: SALARY STATISTICS")
    stats = company.get_salary_statistics()
    print(f"\nTotal payroll: ${stats['total']:,.2f}")
    print(f"Average salary: ${stats['average']:,.2f}")
    print(f"Minimum salary: ${stats['min']:,.2f}")
    print(f"Maximum salary: ${stats['max']:,.2f}")

    print_separator("STAGE 5: WORK PROCESS")
    print(company.show_work_process())

    print_separator("STAGE 6: STATISTICS BY LEVEL")
    levels = ['junior', 'middle', 'senior', 'team lead']
    for level in levels:
        programmers = company.get_programmers_by_level(level)
        print(f"{level.capitalize()}: {len(programmers)} programmers")

    print_separator("STAGE 7: FIRING A PROGRAMMER")
    junior_programmers = company.get_programmers_by_level('junior')
    if junior_programmers:
        company.fire_programmer(junior_programmers[0])
        print(f"\nCurrent number of programmers: {company.get_programmers_count()}")

    print_separator("DEMONSTRATION COMPLETED")
    print(f"\nFinal company state: {company}")
    print("\nFactory Method pattern successfully demonstrated!")
    print("Benefits:")
    print("  ✓ Simplifies creation of different object types")
    print("  ✓ Centralized creation logic")
    print("  ✓ Easy to add new programmer types")
    print("  ✓ Follows Open/Closed principle (SOLID)")
    print_separator()


if __name__ == "__main__":
    main()
