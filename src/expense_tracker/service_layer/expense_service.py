class ExpenseServices:

    def __init__(self, file_persistence):
        self.file_persistence = file_persistence

    def get_expense_files(self):
        return self.file_persistence.get_expense_files()

    def create_expense_file(self, file_name):
        self.file_persistence.create_expense_file(file_name)

    def get_expenses(self, file_name):
        return self.file_persistence.get_expenses(file_name)

    def save_expenses(self, file_name, expenses):
        self.file_persistence.save_expenses(file_name, expenses)