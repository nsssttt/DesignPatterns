from software_company import SoftwareCompany
from software_company.factory import ProgrammerFactory


class CompanyCLI:
    def __init__(self):
        self.company = None
        self.running = True

    def clear_screen(self):
        print("\n" * 2)

    def print_header(self):
        print("=" * 70)
        print(" " * 15 + "СИСТЕМА УПРАВЛІННЯ СОФТВЕРНОЮ КОМПАНІЄЮ")
        print(" " * 20 + "Демонстрація патерну Factory Method")
        print("=" * 70)

    def print_menu(self):
        print("\n" + "=" * 70)
        print("МЕНЮ:")
        print("=" * 70)
        print("1. Створити нову компанію")
        print("2. Найняти програміста")
        print("3. Звільнити програміста")
        print("4. Показати інформацію про команду")
        print("5. Показати детальну інформацію про команду")
        print("6. Показати статистику зарплат")
        print("7. Показати робочий процес")
        print("8. Показати статистику за рівнями")
        print("9. Показати доступні рівні програмістів")
        print("0. Вихід")
        print("=" * 70)

    def get_user_choice(self) -> str:
        return input("\nВведіть ваш вибір: ").strip()

    def create_company(self):
        print("\n" + "-" * 70)
        print("СТВОРЕННЯ НОВОЇ КОМПАНІЇ")
        print("-" * 70)

        company_name = input("Введіть назву компанії: ").strip()

        if not company_name:
            print("Помилка: Назва компанії не може бути порожньою!")
            return

        self.company = SoftwareCompany(company_name)
        print(f"\nУспіх! Компанію '{company_name}' створено.")

    def hire_programmer(self):
        if not self.company:
            print("\nПомилка: Спочатку створіть компанію!")
            return

        print("\n" + "-" * 70)
        print("НАЙМ НОВОГО ПРОГРАМІСТА")
        print("-" * 70)

        print("\nДоступні рівні:", ", ".join(ProgrammerFactory.get_available_levels()))

        level = input("Введіть рівень програміста: ").strip()
        name = input("Введіть ім'я програміста: ").strip()
        specialization = input("Введіть спеціалізацію: ").strip()

        if not level or not name or not specialization:
            print("\nПомилка: Всі поля обов'язкові!")
            return

        try:
            self.company.hire_programmer(level, name, specialization)
            print("\nПрограміста успішно найнято!")
        except ValueError as e:
            print(f"\nПомилка: {e}")

    def fire_programmer(self):
        if not self.company:
            print("\nПомилка: Спочатку створіть компанію!")
            return

        if self.company.get_programmers_count() == 0:
            print("\nНемає програмістів для звільнення!")
            return

        print("\n" + "-" * 70)
        print("ЗВІЛЬНЕННЯ ПРОГРАМІСТА")
        print("-" * 70)
        print(self.company.get_team_info())

        try:
            index = int(input("\nВведіть номер програміста для звільнення: ").strip())

            if 1 <= index <= self.company.get_programmers_count():
                programmer = self.company._programmers[index - 1]
                self.company.fire_programmer(programmer)
                print("\nПрограміста успішно звільнено!")
            else:
                print(f"\nПомилка: Будь ласка, введіть число від 1 до {self.company.get_programmers_count()}")
        except ValueError:
            print("\nПомилка: Будь ласка, введіть коректне число!")

    def show_team_info(self):
        if not self.company:
            print("\nПомилка: Спочатку створіть компанію!")
            return

        print(self.company.get_team_info())

    def show_detailed_info(self):
        if not self.company:
            print("\nПомилка: Спочатку створіть компанію!")
            return

        print(self.company.get_detailed_team_info())

    def show_salary_stats(self):
        if not self.company:
            print("\nПомилка: Спочатку створіть компанію!")
            return

        stats = self.company.get_salary_statistics()

        print("\n" + "=" * 70)
        print("СТАТИСТИКА ЗАРПЛАТ")
        print("=" * 70)
        print(f"Загальний фонд:   ${stats['total']:>12,.2f}")
        print(f"Середня зарплата: ${stats['average']:>12,.2f}")
        print(f"Мінімальна зарплата: ${stats['min']:>12,.2f}")
        print(f"Максимальна зарплата: ${stats['max']:>12,.2f}")
        print("=" * 70)

    def show_work_process(self):
        if not self.company:
            print("\nПомилка: Спочатку створіть компанію!")
            return

        print(self.company.show_work_process())

    def show_level_statistics(self):
        if not self.company:
            print("\nПомилка: Спочатку створіть компанію!")
            return

        print("\n" + "=" * 70)
        print("СТАТИСТИКА ЗА РІВНЯМИ")
        print("=" * 70)

        levels = ['junior', 'middle', 'senior', 'team_lead', 'lead']

        for level in levels:
            programmers = self.company.get_programmers_by_level(level)
            if programmers:
                display_level = "Team Lead" if level in ['team_lead', 'lead'] else level.capitalize()
                print(f"{display_level:15} : {len(programmers)} програміст(ів)")

        print("=" * 70)
        print(f"Всього: {self.company.get_programmers_count()} програміст(ів)")

    def show_available_levels(self):
        print("\n" + "=" * 70)
        print("ДОСТУПНІ РІВНІ ПРОГРАМІСТІВ")
        print("=" * 70)

        levels = ProgrammerFactory.get_available_levels()
        for level in levels:
            print(f"  - {level}")

        print("=" * 70)

    def run(self):
        self.clear_screen()
        self.print_header()

        while self.running:
            self.print_menu()
            choice = self.get_user_choice()

            if choice == '1':
                self.create_company()
            elif choice == '2':
                self.hire_programmer()
            elif choice == '3':
                self.fire_programmer()
            elif choice == '4':
                self.show_team_info()
            elif choice == '5':
                self.show_detailed_info()
            elif choice == '6':
                self.show_salary_stats()
            elif choice == '7':
                self.show_work_process()
            elif choice == '8':
                self.show_level_statistics()
            elif choice == '9':
                self.show_available_levels()
            elif choice == '0':
                self.running = False
                print("\n" + "=" * 70)
                print("Дякуємо за використання Системи управління софтверною компанією!")
                print("=" * 70 + "\n")
            else:
                print("\nНекоректний вибір! Спробуйте ще раз.")

            if self.running and choice != '0':
                input("\nНатисніть Enter для продовження...")


def main():
    cli = CompanyCLI()
    cli.run()


if __name__ == "__main__":
    main()
