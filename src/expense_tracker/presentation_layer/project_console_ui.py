
# Presentation layer for the Expense Tracker application

from expense_tracker.presentation_layer.menu import show_main_menu


class ProjectConsoleUI:

    def __init__(self, expense_services):
        self.expense_services = expense_services

    # Start the application
    def run(self):

        print("============================= Welcome to the Expense Tracker Application =============================\n")

        expense_files = self.list_expense_files()
        print("Available Expense Files:")

        if expense_files:
            for item in expense_files:
                print(item[1])
        else:
            print("No expense files found.")
        print(" ")

        app_running_flag = True

        while app_running_flag:

            main_menu = show_main_menu()

            # Temporarily disabled while testing JSON file viewing.
            # if main_menu == "new":
            #     self.add_new_expense_file()

            if main_menu == "view":
                expense_files = self.list_expense_files()
                self.view_expense_file(expense_files)

            elif main_menu == "exit":
                print("Exiting the application.")
                app_running_flag = False

            else:
                print("Error: Invalid choice. Please try again.")



    # Display available expense files from MySQL
    def list_expense_files(self):
        return self.expense_services.get_database_expense_files()
    


    # View an existing expense file
    def view_expense_file(self, expense_files):

        file_name = input("\nPlease enter the file name: ").strip()

        # Find the file in the existing database records
        selected_file = None

        for item in expense_files:
            if item[1] == file_name:
                selected_file = item
                break

        if selected_file is None:
            print("Error: The specified expense file was not found.")
            return

        # Get file ID and storage type
        file_id = selected_file[0]
        storage_type = selected_file[3]

        # Retrieve entries according to storage type
        if storage_type == "file":
            expenses = self.expense_services.get_file_expenses(file_name)
        else:
            expenses = self.expense_services.get_database_expenses(file_id)

        print("\nViewing expense file:", file_name)

        if not expenses:
            print("No expense entries found.")
            return

        for item in expenses:
            print(item)
