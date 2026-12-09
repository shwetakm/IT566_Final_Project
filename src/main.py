
import os
from pathlib import Path

import yaml

from expense_tracker.persistence_layer.file_persistence_wrapper import FilePersistenceWrapper
from expense_tracker.service_layer.expense_service import ExpenseServices
from expense_tracker.presentation_layer.project_console_ui import ProjectConsoleUI


PROJECT_ROOT = Path(__file__).resolve().parent.parent
CONFIG_FILE = PROJECT_ROOT / "config" / "config.yml"


# Storing password in environment for security reasons
def load_configuration():
    with open(CONFIG_FILE, "r", encoding="utf-8") as file:
        config = yaml.safe_load(file)

    config["database"]["password"] = os.getenv(
        "DB_PASSWORD",
        config["database"].get("password", "")
    )

    return config


def main():

    # JSON persistence for current testing
    file_persistence = FilePersistenceWrapper()

    # Service layer
    expense_services = ExpenseServices(file_persistence)

    # Presentation layer
    application = ProjectConsoleUI(expense_services)

    application.run()


if __name__ == "__main__":
    main()
