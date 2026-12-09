
# Presentation layer for the Expense Tracker application

from expense_tracker.presentation_layer.menu import show_main_menu


class ProjectConsoleUI:

    def __init__(self, expense_services):
        self.expense_services = expense_services

    # Start the application
    def run(self):

        print("============================= Welcome to the Expense Tracker Application =============================\n")

        print("Available Expense Files:")

        # get expense file records from the database.
        self.list_expense_files()

        print(" ")

        app_running_flag = True

        while app_running_flag:

            main_menu = show_main_menu()

            if main_menu == "new":
                self.add_new_expense_file()

            elif main_menu == "view":
                self.view_expense_file()

            elif main_menu == "exit":
                print("Exiting the application.")
                app_running_flag = False

            else:
                print("Error: Invalid choice. Please try again.")

    # Display available expense files
    def list_expense_files(self):

        # database retrieval through ExpenseServices.
        expense_files = self.expense_services.list_expense_files()

        for expense_file in expense_files:
            print(
                expense_file["file_name"],
                "| Storage:",
                expense_file["storage_type"]
            )

    # Create a new expense file
    def add_new_expense_file(self):

        print("Please enter the file name (Recommended format is monthname_year, e.g., January_2024):")

        file_name = input().strip().lower()

        if not file_name.endswith(".json"):
            file_name += ".json"

        print("\nChoose where to save expense entries:")
        print("File: Save to JSON file")
        print("Database: Save to MySQL database")
        print("Both: Save to JSON file and MySQL database")

        storage_type = input("Enter your choice: ").strip().lower()

        if storage_type not in ["file", "database", "both"]:
            print("Invalid storage choice.")
            return

        # ExpenseServices will enter the file name and storage choice in the expense_files db table
        #It will create a JSON file only when storage_type is "file" or "both".

        self.expense_services.create_expense_file(
            file_name, storage_type
        )

        print(file_name + " created successfully.")

    # View an existing expense file
    def view_expense_file(self):

        print("Please enter the file name without extension:")

        file_name = input().strip().lower()

        if not file_name.endswith(".json"):
            file_name += ".json"

        # get the file record from expense_files.
        # storage_type column will determine where expenses are read from.
        expense_file = self.expense_services.get_expense_file(file_name)

        if expense_file is None:
            print("Error: The specified expense file was not found.")
            return

        print("Viewing the expense file:", file_name)

        # ExpenseServices will select the storage location.
        # For "both", MySQL will be the primary source.
        expenses = self.expense_services.get_expenses(
            expense_file["file_id"]
        )

        for item in expenses:
            print(
                f"{item['date']} | {item['category']} | "
                f"${item['amount']} | {item['description']}"
            )
