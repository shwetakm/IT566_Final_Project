
# Presentation layer for the Expense Tracker application

from expense_tracker.presentation_layer.menu import show_main_menu


class ProjectConsoleUI:

    def __init__(self, expense_services):
        self.expense_services = expense_services

    # Start the application
    def run(self):

        print("============================= Welcome to the Expense Tracker Application =============================\n")

        print("Available Expense Files:")
        self.list_expense_files()

        print(" ")

        app_running_flag = True

        while app_running_flag:

            main_menu = show_main_menu()

            # Temporarily disabled while testing JSON file viewing.
            # if main_menu == "new":
            #     self.add_new_expense_file()

            if main_menu == "view":
                self.view_expense_file()

            elif main_menu == "exit":
                print("Exiting the application.")
                app_running_flag = False

            else:
                print("Error: Invalid choice. Please try again.")

    # Display available JSON expense files
    def list_expense_files(self):

        expense_files = self.expense_services.get_expense_files()

        if not expense_files:
            print("No expense files found.")
            return

        for file_name in expense_files:
            print(file_name)

    # View an existing expense file
    def view_expense_file(self):

        expense_files = self.expense_services.get_expense_files()

        if not expense_files:
            print("No expense files available to view.")
            return

        print("\nAvailable Expense Files:")

        for file_name in expense_files:
            print(file_name)

        print("\nPlease enter the file name:")

        file_name = input().strip()

        if not file_name.endswith(".json"):
            file_name += ".json"

        if file_name not in expense_files:
            print("Error: The specified expense file was not found.")
            return

        expenses = self.expense_services.get_expenses(file_name)

        print("\nViewing expense file:", file_name)

        if not expenses:
            print("No expense entries found.")
            return

        for item in expenses:
            print(
                f"{item['date']} | {item['category']} | "
                f"${item['amount']} | {item['description']}"
            )
