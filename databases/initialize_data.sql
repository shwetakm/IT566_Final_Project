
USE expensetracker_pro;

INSERT IGNORE INTO expense_categories
    (category_name, category_description)
VALUES
    ('Food', 'Food and dining expenses'),
    ('Education', 'Education and learning expenses'),
    ('Utilities', 'Household utility expenses'),
    ('Health', 'Medical and healthcare expenses'),
    ('Other', 'Miscellaneous expenses');
