# Project Notes

## Database Design

    expense_categories              expense_files
    ------------------              -------------
    category_id (PK)                file_id (PK)
    category_name                   file_name
    category_description            creation_date
          |                         storage_type
          |                               |
          +------- expense_entries -------+
                   ---------------
                   expense_id (PK)
                   category_id (FK)
                   file_id (FK)
                   amount
                   date
                   description
                   creation_date

- One expense file can have many expenses entries in `expense_entries`.
- Files stored only as "File" keep their entries in JSON, not in `expense_entries`.

## How to Use

1. Start MAMP and run `./build.sh --runmain`.
2. Type `new` to create an expense file, then choose File, Database or Both.
3. Type `view` to open a file.
4. Type `add` to enter an expense. Use the date format YYYY-MM-DD.
5. Type `filter` to search by category or date range.
6. Type `export` to create a CSV file.
7. Type `return` to go back, and `exit` to close the app.

## Known Limitations

- Input validations are not implemented.
