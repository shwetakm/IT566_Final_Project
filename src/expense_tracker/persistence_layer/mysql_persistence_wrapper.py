
# Defines the MySQLPersistenceWrapper class

import logging

from mysql.connector import Error
from mysql.connector.pooling import MySQLConnectionPool


class MySQLPersistenceWrapper:

    def __init__(self, config: dict) -> None:

        self._config_dict = config
        self.META = config["meta"]
        self.DATABASE = config["database"]

        self._logger = logging.getLogger(self.__class__.__name__)

        self.DB_CONFIG = {}

        connection_config = self.DATABASE["connection"]["config"]

        self.DB_CONFIG["database"] = connection_config["database"]
        self.DB_CONFIG["user"] = connection_config["user"]
        self.DB_CONFIG["host"] = connection_config["host"]
        self.DB_CONFIG["port"] = connection_config["port"]
        self.DB_CONFIG["password"] = connection_config["password"]


        # Database Connection
        self._connection_pool = (
            self._initialize_database_connection_pool(self.DB_CONFIG)
        )


        # SQL Query Constants
        self.SELECT_ALL_EXPENSE_FILES = (
            "SELECT file_id, file_name, creation_date, storage_type "
            "FROM expense_files "
            "ORDER BY file_id"
        )

        self.SELECT_EXPENSE_FILE_BY_NAME = (
            "SELECT file_id, file_name, creation_date, storage_type "
            "FROM expense_files "
            "WHERE file_name = %s"
        )

        self.SELECT_EXPENSE_ENTRIES_BY_FILE_ID = (
            "SELECT expense_id, category_id, amount, `date`, "
            "description, creation_date "
            "FROM expense_entries "
            "WHERE file_id = %s "
            "ORDER BY `date`"
        )

        self.SELECT_ALL_CATEGORIES = (
            "SELECT category_id, category_name "
            "FROM expense_categories "
            "ORDER BY category_id"
        )
        
        self.SELECT_CATEGORY_NAME_BY_ID = (
            "SELECT category_name "
            "FROM expense_categories "
            "WHERE category_id = %s"
        )

        self.INSERT_EXPENSE_FILE = (
            "INSERT INTO expense_files (file_name, storage_type) "
            "VALUES (%s, %s)"
        )

        self.INSERT_EXPENSE = (
            "INSERT INTO expense_entries "
            "(category_id, amount, `date`, description, file_id) "
            "VALUES (%s, %s, %s, %s, %s)"
        )

        self.SELECT_EXPENSES_FOR_EXPORT = (
            "SELECT c.category_name AS category, e.amount, "
            "e.`date` AS date, e.description "
            "FROM expense_entries e "
            "JOIN expense_categories c ON e.category_id = c.category_id "
            "WHERE e.file_id = %s "
            "ORDER BY e.`date`"
        )


    # Retrieve all expense file records
    def get_expense_files(self):

        connection = None
        cursor = None

        try:
            connection = self._connection_pool.get_connection()
            cursor = connection.cursor()

            cursor.execute(self.SELECT_ALL_EXPENSE_FILES)

            results = cursor.fetchall()

            return results

        except Error as error:
            self._logger.error(
                "Error retrieving expense files: %s", error
            )
            raise

        finally:
            if cursor is not None:
                cursor.close()

            if connection is not None:
                connection.close()


    # Retrieve entries for a selected file
    def get_expenses(self, file_id):

        connection = None
        cursor = None

        try:
            connection = self._connection_pool.get_connection()
            cursor = connection.cursor()

            cursor.execute(
                self.SELECT_EXPENSE_ENTRIES_BY_FILE_ID,
                (file_id,)
            )

            results = cursor.fetchall()

            return results

        except Error as error:
            self._logger.error(
                "Error retrieving expenses: %s", error
            )
            raise

        finally:
            if cursor is not None:
                cursor.close()

            if connection is not None:
                connection.close()


    # Retrieve category name
    def get_category_name(self, category_id):

        connection = None
        cursor = None

        try:
            connection = self._connection_pool.get_connection()
            cursor = connection.cursor()

            cursor.execute(
                self.SELECT_CATEGORY_NAME_BY_ID,
                (category_id,)
            )

            results = cursor.fetchone()

            if results:
                return results[0]

            return None

        except Error as error:
            self._logger.error(
                "Problem with get_category_name(): %s", error
            )
            raise

        finally:
            if cursor is not None:
                cursor.close()

            if connection is not None:
                connection.close()


    # Create a new expense file 
    def create_expense_file(self, file_name, storage_type):

        connection = None
        cursor = None

        try:
            connection = self._connection_pool.get_connection()
            cursor = connection.cursor()

            cursor.execute(
                self.INSERT_EXPENSE_FILE,
                (file_name, storage_type)
            )

            connection.commit()

            return cursor.lastrowid

        except Error as error:
            self._logger.error(
                "Problem with create_expense_file(): %s", error
            )
            raise

        finally:
            if cursor is not None:
                cursor.close()

            if connection is not None:
                connection.close()

    def _initialize_database_connection_pool(self, config: dict):
        """Initializes the database connection pool."""

        try:
            self._logger.info("Creating database connection pool...")

            cnx_pool = MySQLConnectionPool(
                pool_name=self.DATABASE["pool"]["name"],
                pool_size=self.DATABASE["pool"]["size"],
                pool_reset_session=self.DATABASE["pool"]["reset_session"],
                use_pure=self.DATABASE["pool"]["use_pure"],
                **config
            )

            self._logger.info(
                "Database connection pool created successfully."
            )

            return cnx_pool

        except Error as error:
            self._logger.error(
                "Problem creating database connection pool: %s", error
            )
            raise

    # Retrieve all expense categories
    def get_categories(self):

        connection = None
        cursor = None

        try:
            connection = self._connection_pool.get_connection()
            cursor = connection.cursor()

            cursor.execute(self.SELECT_ALL_CATEGORIES)

            results = cursor.fetchall()

            return results

        except Error as error:
            self._logger.error(
                "Error retrieving expense categories: %s", error
            )
            raise

        finally:
            if cursor is not None:
                cursor.close()

            if connection is not None:
                connection.close()

    
    def save_expense(self, file_id, expense):
        connection = None
        cursor = None

        try:
            connection = self._connection_pool.get_connection()
            cursor = connection.cursor()

            cursor.execute(
                self.INSERT_EXPENSE,
                (
                    expense["category"],
                    expense["amount"],
                    expense["date"],
                    expense["description"],
                    file_id
                )
            )

            connection.commit()

        except Error as error:
            self._logger.error("Error adding expense: %s", error)
            raise

        finally:
            if cursor is not None:
                cursor.close()

            if connection is not None:
                connection.close()


    # Retrieve expenses for CSV export
    def get_expenses_for_export(self, file_id):

        connection = None
        cursor = None

        try:
            connection = self._connection_pool.get_connection()
            cursor = connection.cursor(dictionary=True)

            cursor.execute(
                self.SELECT_EXPENSES_FOR_EXPORT,
                (file_id,)
            )

            results = cursor.fetchall()

            return results

        except Error as error:
            self._logger.error(
                "Error retrieving expenses for export: %s", error
            )
            raise

        finally:
            if cursor is not None:
                cursor.close()

            if connection is not None:
                connection.close()