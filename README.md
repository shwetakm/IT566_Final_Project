# Expense Tracker

A Python console application to manage monthly expenses. Expenses can be saved to a JSON file, a MySQL database, or both.

## Features

- Create a new expense file and choose where to store it: File, Database or Both
- View an expense file
- Add expense entries
- Filter expenses by category or date range
- Export expenses to CSV

## Requirements

- Python 3.14 and Pipenv
- MAMP (MySQL)
- Git Bash (Windows)

## How to Run

Start MAMP, then run these from the project folder:

    ./build.sh --install     # install packages
    ./build.sh --createdb    # create database, tables and sample data
    ./build.sh --runmain     # run the application

To delete the database:

    ./build.sh --dropdb

Database settings are in `config/config.yml`. Enter your MySQL password when asked, or set the `DB_PASSWORD` environment variable.

The scripts in `databases/` expect MAMP in `C:\MAMP`, port 3306 and the login `root` / `root`.

## Folder Structure

    IT566_Final_Project/
    ├── build.sh                      commands to install, run and manage the database
    ├── Pipfile                       project packages
    ├── Pipfile.lock
    ├── README.md
    ├── .gitignore
    ├── config/
    │   └── config.yml                database connection settings
    ├── databases/
    │   ├── create_database.sh
    │   ├── drop_database.sh
    │   └── expensetracker_pro.sql    tables and sample data
    ├── docs/                         documentation
    ├── logs/                         reserved for log files
    ├── tests/                        test files
    └── src/
        ├── main.py                   starts the application
        └── expense_tracker/
            ├── presentation_layer/
            │   ├── menu.py                     shows the menus
            │   └── project_console_ui.py       takes input and shows output
            ├── service_layer/
            │   └── expense_service.py          connects the UI to storage
            ├── persistence_layer/
            │   ├── file_persistence_wrapper.py     JSON and CSV
            │   └── mysql_persistence_wrapper.py    MySQL
            └── data/
                ├── json_reports/     expense files
                └── csv_reports/      exported files

## Application Layers

    User
      |
    Presentation layer
      |
    Service layer
      |
    Persistence layer
      |            |
    JSON/CSV     MySQL

## Project Flow

1. `main.py` reads `config.yml`, gets the password and starts the application.
2. The list of expense files is read from the database.
3. The main menu offers:
   - **New:** enter a file name and choose File, Database or Both.
   - **View:** enter a file name to see its entries.
   - **Exit:** close the application.
4. After opening a file, the sub menu offers:
   - **Add:** choose a category, then enter amount, date and description.
   - **Export:** save the entries to a CSV file.
   - **Filter:** show entries by category or date range.
   - **Return:** go back to the main menu.

Files stored as "Both" save each entry to JSON and MySQL, and are read from MySQL.

The database must be running for all storage types, because the file list and categories are stored there.

## Database Tables

| Table | Stores |
|---|---|
| `expense_categories` | category names |
| `expense_files` | file names and storage type |
| `expense_entries` | expenses, linked to a category and a file |
