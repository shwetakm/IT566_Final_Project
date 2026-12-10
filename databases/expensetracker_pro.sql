CREATE DATABASE expensetracker_pro;
USE expensetracker_pro;

CREATE TABLE expense_categories (
    category_id INT AUTO_INCREMENT PRIMARY KEY,
    category_name VARCHAR(100) NOT NULL UNIQUE,
    category_description VARCHAR(255)
);

CREATE TABLE expense_files (
    file_id INT AUTO_INCREMENT PRIMARY KEY,
    file_name VARCHAR(255) NOT NULL UNIQUE,
    creation_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    storage_type VARCHAR(20) NOT NULL DEFAULT 'database'
);

CREATE TABLE expense_entries (
    expense_id INT AUTO_INCREMENT PRIMARY KEY,
    category_id INT NOT NULL,
    file_id INT NOT NULL,
    amount DECIMAL(10,2) NOT NULL,
    `date` DATE NOT NULL,
    description VARCHAR(255),
    creation_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (category_id) REFERENCES expense_categories (category_id),
    FOREIGN KEY (file_id) REFERENCES expense_files (file_id)
);

INSERT INTO `expense_categories` (`category_id`, `category_name`, `category_description`) VALUES
(1, 'Food', 'Expenses for groceries, dining out, snacks, and beverages.'),
(2, 'Education', 'Expenses for tuition, books, school supplies, courses, and educational resources.'),
(3, 'Utilities', 'Household expenses for electricity, water, gas, internet, and other essential services.'),
(4, 'Health', 'Expenses for medical appointments, medications, healthcare services, and wellness.'),
(5, 'Other', 'Miscellaneous expenses that do not fit into the other categories.');

INSERT INTO `expense_files` (`file_id`, `file_name`, `creation_date`, `storage_type`) VALUES
(1, 'January_2026', '2026-12-10 08:45:04', 'file'),
(2, 'February_2026', '2026-12-10 08:45:04', 'database'),
(3, 'March_2026', '2026-12-10 08:45:04', 'database'),
(4, 'January_2027', '2026-12-10 18:06:42', 'both'),
(5, 'demo', '2026-12-10 18:39:23', 'file');

INSERT INTO `expense_entries` (`expense_id`, `category_id`, `amount`, `date`, `description`, `creation_date`, `file_id`) VALUES
(1, 1, 45.50, '2026-01-05', 'Grocery shopping', '2026-12-10 08:46:57', 2),
(2, 2, 120.00, '2026-01-08', 'Course materials', '2026-12-10 08:46:57', 2),
(3, 3, 85.75, '2026-01-10', 'Electricity bill', '2026-12-10 08:46:57', 2),
(4, 4, 35.00, '2026-01-12', 'Pharmacy expenses', '2026-12-10 08:46:57', 2),
(5, 1, 62.30, '2026-01-15', 'Weekly groceries', '2026-12-10 08:46:57', 2),
(6, 5, 25.00, '2026-01-18', 'Miscellaneous expenses', '2026-12-10 08:46:57', 2),
(7, 3, 95.00, '2026-01-20', 'Internet bill', '2026-12-10 08:46:57', 2),
(8, 1, 28.50, '2026-01-22', 'Vegetables and fruits', '2026-12-10 08:46:57', 2),
(9, 4, 400.00, '2026-04-24', 'another demo', '2026-12-10 21:07:24', 3),
(10, 2, 222.00, '2026-12-12', 'demo', '2026-12-10 21:17:03', 4);

