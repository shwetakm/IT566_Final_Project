
import json
from pathlib import Path
import csv

EXPENSE_FOLDER = Path("src/expense_tracker/data/json_reports")

class FilePersistenceWrapper:

    def __init__(self):
        EXPENSE_FOLDER.mkdir(parents=True, exist_ok=True)

    # Create an empty JSON expense file
    def create_expense_file(self, file_name):
        file_path = EXPENSE_FOLDER / f"{file_name}.json"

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


    # Export json expense entries to CSV
    def export_expenses_to_csv(self, file_name, expenses):

        csv_folder = Path("src/expense_tracker/data/csv_reports")
        csv_folder.mkdir(parents=True, exist_ok=True)

        csv_file_path = csv_folder / f"{file_name}.csv"

        try:
            with open(csv_file_path, "w", newline="", encoding="utf-8") as csvfile:
                fieldnames = ["category", "amount", "date", "description"]
                writer = csv.DictWriter(csvfile, fieldnames=fieldnames)

                writer.writeheader()
                writer.writerows(expenses)

            print(f"Expenses exported successfully to {csv_file_path}")

        except Exception as error:
            print(f"Error exporting expenses to CSV: {error}")
