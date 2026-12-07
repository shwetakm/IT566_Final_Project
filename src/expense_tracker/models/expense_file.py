class ExpenseFile:
    def __init__(self, file_path):
        self.file_path = file_path
        self.expenses = []

    def load_expenses(self):
        # Logic to load expenses from the file
        pass

    def save_expenses(self):
        # Logic to save expenses to the file
        pass

    def add_expense(self, expense):
        self.expenses.append(expense)
        self.save_expenses()

    def get_expenses(self):
        return self.expenses