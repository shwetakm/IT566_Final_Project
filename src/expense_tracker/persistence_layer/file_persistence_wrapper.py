
import json
from pathlib import Path

EXPENSE_FOLDER = Path("src/expense_tracker/data/json_reports")

class FilePersistenceWrapper:

    def __init__(self):
        EXPENSE_FOLDER.mkdir(parents=True, exist_ok=True)

    def create_expense_file(self, file_name):
        file_path = EXPENSE_FOLDER / file_name

        if file_path.exists():
            raise FileExistsError(
                "The expense file already exists."
            )

        with open(file_path, "x", encoding="utf-8") as file:
            json.dump([], file, indent=4)

    def get_expenses(self, file_name):
        file_path = EXPENSE_FOLDER / file_name

        with open(file_path, "r", encoding="utf-8") as file:
            content = file.read().strip()

            if not content:
                return []

            return json.loads(content)

    def save_expenses(self, file_name, expenses):
        file_path = EXPENSE_FOLDER / file_name

        with open(file_path, "w", encoding="utf-8") as file:
            json.dump(expenses, file, indent=4)


    def get_expense_files(self):
        expense_files = []

        for file_path in EXPENSE_FOLDER.glob("*.json"):
            expense_files.append(file_path.name)

        return expense_files