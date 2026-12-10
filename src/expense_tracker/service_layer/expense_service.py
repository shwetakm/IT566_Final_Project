class ExpenseServices:

    def __init__(self, file_persistence, mysql_persistence):
        self.file_persistence = file_persistence
        self.mysql_persistence = mysql_persistence

    def get_database_categories(self):
        return self.mysql_persistence.get_categories()

    def get_category_name(self, category_id):
        return self.mysql_persistence.get_category_name(category_id) 

    # JSON file operations
    def get_expense_files(self):
        return self.file_persistence.get_expense_files()

    def get_file_expenses(self, file_name):
        return self.file_persistence.get_expenses(file_name)

    def create_file_expense_file(self, file_name):
        return self.file_persistence.create_expense_file(file_name)

    def save_file_expenses(self, file_name, expenses):
        return self.file_persistence.save_expenses(file_name, expenses)

    def export_expenses_to_csv(self, file_name, expenses):
        return self.file_persistence.export_expenses_to_csv(file_name, expenses)


    # MySQL database operations
    def get_database_expense_files(self):
        return self.mysql_persistence.get_expense_files()

    def get_database_expense_file(self, file_name):
        return self.mysql_persistence.get_expense_file(file_name)
  
    def get_database_expenses(self, file_id):
        return self.mysql_persistence.get_expenses(file_id)

    def create_database_expense_file(self, file_name, storage_type):
        return self.mysql_persistence.create_expense_file(
            file_name,
            storage_type
        )

    def save_database_expense(self, file_id, expense):
        return self.mysql_persistence.save_expense(file_id, expense)

    def get_database_expenses_for_export(self, file_id):
        return self.mysql_persistence.get_expenses_for_export(file_id)


    