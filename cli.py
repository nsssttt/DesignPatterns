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
        print(" " * 15 + "SOFTWARE COMPANY MANAGEMENT SYSTEM")
        print(" " * 20 + "Factory Method Pattern Demo")
        print("=" * 70)

    def print_menu(self):
        print("\n" + "=" * 70)
        print("MENU:")
        print("=" * 70)
        print("1. Create a new company")
        print("2. Hire a programmer")
        print("3. Fire a programmer")
        print("4. Show team information")
        print("5. Show detailed team information")
        print("6. Show salary statistics")
        print("7. Show work process")
        print("8. Show statistics by level")
        print("9. Show available programmer levels")
        print("0. Exit")
        print("=" * 70)

    def get_user_choice(self) -> str:
        return input("\nEnter your choice: ").strip()

    def create_company(self):
        print("\n" + "-" * 70)
        print("CREATE NEW COMPANY")
        print("-" * 70)

        company_name = input("Enter company name: ").strip()

        if not company_name:
            print("Error: Company name cannot be empty!")
            return

        self.company = SoftwareCompany(company_name)
        print(f"\nSuccess! Company '{company_name}' has been created.")

    def hire_programmer(self):
        if not self.company:
            print("\nError: Please create a company first!")
            return

        print("\n" + "-" * 70)
        print("HIRE NEW PROGRAMMER")
        print("-" * 70)

        print("\nAvailable levels:", ", ".join(ProgrammerFactory.get_available_levels()))

        level = input("Enter programmer level: ").strip()
        name = input("Enter programmer name: ").strip()
        specialization = input("Enter specialization: ").strip()

        if not level or not name or not specialization:
            print("\nError: All fields are required!")
            return

        try:
            self.company.hire_programmer(level, name, specialization)
            print("\nProgrammer hired successfully!")
        except ValueError as e:
            print(f"\nError: {e}")

    def fire_programmer(self):
        if not self.company:
            print("\nError: Please create a company first!")
            return

        if self.company.get_programmers_count() == 0:
            print("\nNo programmers to fire!")
            return

        print("\n" + "-" * 70)
        print("FIRE PROGRAMMER")
        print("-" * 70)
        print(self.company.get_team_info())

        try:
            index = int(input("\nEnter programmer number to fire: ").strip())

            if 1 <= index <= self.company.get_programmers_count():
                programmer = self.company._programmers[index - 1]
                self.company.fire_programmer(programmer)
                print("\nProgrammer fired successfully!")
            else:
                print(f"\nError: Please enter a number between 1 and {self.company.get_programmers_count()}")
        except ValueError:
            print("\nError: Please enter a valid number!")

    def show_team_info(self):
        if not self.company:
            print("\nError: Please create a company first!")
            return

        print(self.company.get_team_info())

    def show_detailed_info(self):
        if not self.company:
            print("\nError: Please create a company first!")
            return

        print(self.company.get_detailed_team_info())

    def show_salary_stats(self):
        if not self.company:
            print("\nError: Please create a company first!")
            return

        stats = self.company.get_salary_statistics()

        print("\n" + "=" * 70)
        print("SALARY STATISTICS")
        print("=" * 70)
        print(f"Total payroll:   ${stats['total']:>12,.2f}")
        print(f"Average salary:  ${stats['average']:>12,.2f}")
        print(f"Minimum salary:  ${stats['min']:>12,.2f}")
        print(f"Maximum salary:  ${stats['max']:>12,.2f}")
        print("=" * 70)

    def show_work_process(self):
        if not self.company:
            print("\nError: Please create a company first!")
            return

        print(self.company.show_work_process())

    def show_level_statistics(self):
        if not self.company:
            print("\nError: Please create a company first!")
            return

        print("\n" + "=" * 70)
        print("STATISTICS BY LEVEL")
        print("=" * 70)

        levels = ['junior', 'middle', 'senior', 'team_lead', 'lead']

        for level in levels:
            programmers = self.company.get_programmers_by_level(level)
            if programmers:
                display_level = "Team Lead" if level in ['team_lead', 'lead'] else level.capitalize()
                print(f"{display_level:15} : {len(programmers)} programmer(s)")

        print("=" * 70)
        print(f"Total: {self.company.get_programmers_count()} programmer(s)")

    def show_available_levels(self):
        print("\n" + "=" * 70)
        print("AVAILABLE PROGRAMMER LEVELS")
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
                print("Thank you for using Software Company Management System!")
                print("=" * 70 + "\n")
            else:
                print("\nInvalid choice! Please try again.")

            if self.running and choice != '0':
                input("\nPress Enter to continue...")


def main():
    cli = CompanyCLI()
    cli.run()


if __name__ == "__main__":
    main()
