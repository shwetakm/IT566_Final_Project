
import os
from pathlib import Path

import yaml
from expense_tracker.presentation_layer.project_console_ui import ProjectConsoleUI


PROJECT_ROOT = Path(__file__).resolve().parent.parent
CONFIG_FILE = PROJECT_ROOT / "config" / "config.yml"

#storing password in env for security reasons
def load_configuration():
    with open(CONFIG_FILE, "r", encoding="utf-8") as file:
        config = yaml.safe_load(file)

    config["database"]["password"] = os.getenv(
        "DB_PASSWORD",
        config["database"].get("password", "")
    )

    return config


def main():
    config = load_configuration()


    application = ProjectConsoleUI(None)
    application.run()


if __name__ == "__main__":
    main()
