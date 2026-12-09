
CREATE DATABASE IF NOT EXISTS expensetracker_pro;

USE expensetracker_pro;

CREATE TABLE IF NOT EXISTS expense_categories (
    category_id INT(11) NOT NULL AUTO_INCREMENT,
    category_name VARCHAR(100) NOT NULL,
    category_description VARCHAR(255) DEFAULT NULL,
    PRIMARY KEY (category_id),
    UNIQUE KEY uq_category_name (category_name)
) ENGINE=InnoDB DEFAULT CHARSET=utf8;

CREATE TABLE IF NOT EXISTS expense_files (
    file_id INT(11) NOT NULL AUTO_INCREMENT,
    file_name VARCHAR(100) NOT NULL,
    creation_date TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    storage_type VARCHAR(20) NOT NULL DEFAULT 'database',
    PRIMARY KEY (file_id),
    UNIQUE KEY uq_file_name (file_name)
) ENGINE=InnoDB DEFAULT CHARSET=utf8;

CREATE TABLE IF NOT EXISTS expense_entries (
    expense_id INT(11) NOT NULL AUTO_INCREMENT,
    category_id INT(11) NOT NULL,
    file_id INT(11) NOT NULL,
    amount DECIMAL(10,2) NOT NULL,
    `date` DATE NOT NULL,
    description VARCHAR(255) DEFAULT NULL,
    creation_date TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (expense_id),
    KEY fk_expense_category (category_id),
    KEY idx_expense_file (file_id),
    CONSTRAINT fk_expense_category
        FOREIGN KEY (category_id)
        REFERENCES expense_categories (category_id)
        ON UPDATE CASCADE,
    CONSTRAINT fk_expense_file
        FOREIGN KEY (file_id)
        REFERENCES expense_files (file_id)
        ON UPDATE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8;
