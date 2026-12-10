
import json
from pathlib import Path

EXPENSE_FOLDER = Path("src/expense_tracker/data/json_reports")

class FilePersistenceWrapper:

    def __init__(self):
        EXPENSE_FOLDER.mkdir(parents=True, exist_ok=True)

    # Create an empty JSON expense file
    def create_expense_file(self, file_name):
        file_path = EXPENSE_FOLDER / f"{file_name}.json"

        if file_path.exists():
            raise FileExistsError(
                "The expense file already exists."
            )

        with open(file_path, "x", encoding="utf-8") as file:
            json.dump([], file, indent=4)


    # Retrieve expense entries from JSON
    def get_expenses(self, file_name):
        file_path = EXPENSE_FOLDER / f"{file_name}.json"

        if not file_path.exists():
            raise FileNotFoundError(
                "The expense file was not found."
            )

        with open(file_path, "r", encoding="utf-8") as file:
            content = file.read().strip()

            if not content:
                return []

            return json.loads(content)


    # Save expense entries to JSON
    def save_expenses(self, file_name, expenses):
        file_path = EXPENSE_FOLDER / f"{file_name}.json"

        if not file_path.exists():
            raise FileNotFoundError(
                "The expense file was not found."
            )

        with open(file_path, "w", encoding="utf-8") as file:
            json.dump(expenses, file, indent=4)


