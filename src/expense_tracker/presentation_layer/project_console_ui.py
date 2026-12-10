
# Presentation layer for the Expense Tracker application

from expense_tracker.presentation_layer.menu import show_main_menu, show_expense_menu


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



    # Display available expense files from MySQL
    def list_expense_files(self):
        return self.expense_services.get_database_expense_files()
    


    # View an existing expense file
    def view_expense_file(self, file_name=None):

        if not file_name:
            file_name = input("\nPlease enter the file name: ").strip()

        # Find the file in the existing database records
        selected_file = None

        expense_files = self.list_expense_files()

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
        else:
            for item in expenses:
                print(item)

        submenu_running_flag = True
        
        while submenu_running_flag:
            user_choice = show_expense_menu() # new entry | export | filter

            if user_choice == "add":
                self.add_new_expense_entry(selected_file)
            elif user_choice == "export":
                if storage_type == "file":
                    expenses = self.expense_services.get_file_expenses(file_name)
                else:
                    expenses = self.expense_services.get_database_expenses_for_export(file_id)

                self.expense_services.export_expenses_to_csv(
                    file_name, expenses
                )
            elif user_choice == "filter":
                self.filter_expenses(selected_file)
            elif user_choice == "return":
                submenu_running_flag = False
                print("Returning to the main menu...")
            else:
                print("Error: Invalid choice. Please try again.")


    # Creates a new expense file
    def add_new_expense_file(self):

        file_name = input("\nEnter expense file name: ").strip()

        if not file_name:
            print("Error: File name cannot be empty.")
            return

        # Check whether the expense file already exists
        expense_files = self.list_expense_files()

        for item in expense_files:
            if item[1] == file_name:
                print("Error: Expense file already exists.")
                return

        # Select storage type
        print("\nSelect storage type:")
        print("1. File")
        print("2. Database")
        print("3. Both")

        storage_choice = input("Enter your choice: ").strip()

        if storage_choice == "1":
            storage_type = "file"
        elif storage_choice == "2":
            storage_type = "database"
        elif storage_choice == "3":
            storage_type = "both"
        else:
            print("Invalid storage choice.")
            return

        try:
            if storage_type in ("file", "both"):
                self.expense_services.create_file_expense_file(file_name)

            self.expense_services.create_database_expense_file(
                file_name,
                storage_type
            )

            print("\nExpense file created successfully.")
            self.view_expense_file(file_name)

        except Exception as error:
            print(f"Problem creating expense file: {error}")

    # Adds a new expense entry to the selected expense file/db
    def add_new_expense_entry(self, selected_file):

        file_id = selected_file[0]
        file_name = selected_file[1]
        storage_type = selected_file[3]

        categories = self.expense_services.get_database_categories()

        print("\nExpense Categories:")
        for item in categories:
            print(f"Category ID: {item[0]}: {item[1]}")

        while True:
            category_id = int(input("Enter category ID: "))

            category_name = self.expense_services.get_category_name(category_id)

            if category_name is not None:
                break

            print("Invalid category ID. Please try again.")

        amount = float(input("Enter expense amount: "))
        expense_date = input("Enter expense date (YYYY-MM-DD): ").strip()
        description = input("Enter expense description: ").strip()

       
       

        try:
            if storage_type in ("file", "both"):

                new_expense = {
                            "category": category_name,
                            "amount": amount,
                            "date": expense_date,
                            "description": description
                        }
                 
                expenses = self.expense_services.get_file_expenses(file_name)
                expenses.append(new_expense)

                self.expense_services.save_file_expenses(
                    file_name, expenses
                )

            if storage_type in ("database", "both"):
                new_expense = {
                            "category": category_id,
                            "amount": amount,
                            "date": expense_date,
                            "description": description
                        }
                self.expense_services.save_database_expense(
                    file_id, new_expense
                )

            print("\nExpense entry added successfully.")

        except Exception as error:
            print(f"Problem adding expense entry: {error}")


    # Filters and displays expenses based on category or date range
    def filter_expenses(self, selected_file):

        file_id = selected_file[0]
        file_name = selected_file[1]
        storage_type = selected_file[3]

        categories = self.expense_services.get_database_categories()

        print("\n------------ Filter and Display Expenses ------------")

        for category in categories:
            print(f"{category[0]}. {category[1]}")

        print("6. Date Range")
        print("7. Return")

        category_filter = input("Enter your choice: ").strip()

        if category_filter == "7":
            return

        if category_filter == "6":
            start_date = input("Start date (YYYY-MM-DD): ").strip()
            end_date = input("End date (YYYY-MM-DD): ").strip()

            if storage_type == "file":
                expenses = self.expense_services.get_file_expenses(file_name)

                for item in expenses:
                    if start_date <= item["date"] <= end_date:
                        print(
                            f'{item["category"]} | {item["date"]} | '
                            f'${item["amount"]} | {item["description"]}'
                        )

            else:
                expenses = self.expense_services.get_database_expenses(file_id)

                for item in expenses:
                    if start_date <= str(item[3]) <= end_date:
                        category_name = self.expense_services.get_category_name(item[1])
                        print(
                            f'{category_name} | {item[3]} | '
                            f'${item[2]} | {item[4]}'
                        )

        else:
            category_id = int(category_filter)

            category_name = self.expense_services.get_category_name(category_id)

            if category_name is None:
                print("Invalid category ID.")
                return

            if storage_type == "file":
                expenses = self.expense_services.get_file_expenses(file_name)
                print("file expenses:", expenses)

                for item in expenses:
                    if item["category"] == category_name:
                        print(
                            f'{item["category"]} | {item["date"]} | '
                            f'${item["amount"]} | {item["description"]}'
                        )

            else:
                expenses = self.expense_services.get_database_expenses(file_id)
    
                for item in expenses:
                    if item[1] == category_id:
                        print(
                            f'{category_name} | {item[3]} | '
                            f'${item[2]} | {item[4]}'
                        )