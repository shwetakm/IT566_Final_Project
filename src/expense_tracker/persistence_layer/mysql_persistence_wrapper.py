
"""Defines the MySQLPersistenceWrapper class."""

import logging

from mysql.connector import Error
from mysql.connector.pooling import MySQLConnectionPool


class MySQLPersistenceWrapper:
    """Implements database operations for the Expense Tracker."""

    def __init__(self, config: dict) -> None:
        """Initializes the MySQL persistence wrapper."""

        self._config_dict = config
        self.META = config["meta"]
        self.DATABASE = config["database"]

        self._logger = logging.getLogger(self.__class__.__name__)

        # Database Configuration Constants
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

        self.SELECT_CATEGORY_NAME_BY_ID = (
            "SELECT category_name "
            "FROM expense_categories "
            "WHERE category_id = %s"
        )

        self.INSERT_EXPENSE_FILE = (
            "INSERT INTO expense_files (file_name, storage_type) "
            "VALUES (%s, %s)"
        )

    def get_expense_files(self) -> list:
        """Returns a list of all expense files."""

        cursor = None
        results = None

        try:
            connection = self._connection_pool.get_connection()

            with connection:
                cursor = connection.cursor()

                with cursor:
                    cursor.execute(self.SELECT_ALL_EXPENSE_FILES)
                    results = cursor.fetchall()

                return results

        except Error as e:
            self._logger.error(f"Problem with get_expense_files(): {e}")
            raise

        finally:
            if cursor:
                cursor.close()

            if "connection" in locals() and connection.is_connected():
                connection.close()

    def get_expense_file(self, file_name):
        """Returns an expense file matching the given file name."""

        cursor = None
        results = None

        try:
            connection = self._connection_pool.get_connection()

            with connection:
                cursor = connection.cursor()

                with cursor:
                    cursor.execute(
                        self.SELECT_EXPENSE_FILE_BY_NAME,
                        (file_name,)
                    )
                    results = cursor.fetchone()

                return results

        except Error as e:
            self._logger.error(f"Problem with get_expense_file(): {e}")
            raise

        finally:
            if cursor:
                cursor.close()

            if "connection" in locals() and connection.is_connected():
                connection.close()

    def get_expenses(self, file_id):
        """Returns expenses belonging to a given expense file."""

        cursor = None
        results = None

        try:
            connection = self._connection_pool.get_connection()

            with connection:
                cursor = connection.cursor()

                with cursor:
                    cursor.execute(
                        self.SELECT_EXPENSE_ENTRIES_BY_FILE_ID,
                        (file_id,)
                    )
                    results = cursor.fetchall()

                return results

        except Error as e:
            self._logger.error(f"Problem with get_expenses(): {e}")
            raise

        finally:
            if cursor:
                cursor.close()

            if "connection" in locals() and connection.is_connected():
                connection.close()

    def get_category_name(self, category_id):
        """Returns the category name for a given category ID."""

        cursor = None
        results = None

        try:
            connection = self._connection_pool.get_connection()

            with connection:
                cursor = connection.cursor()

                with cursor:
                    cursor.execute(
                        self.SELECT_CATEGORY_NAME_BY_ID,
                        (category_id,)
                    )
                    results = cursor.fetchone()

                if results:
                    return results[0]

                return None

        except Error as e:
            self._logger.error(f"Problem with get_category_name(): {e}")
            raise

        finally:
            if cursor:
                cursor.close()

            if "connection" in locals() and connection.is_connected():
                connection.close()

    def create_expense_file(self, file_name, storage_type):
        """Creates a new expense file record."""

        cursor = None

        try:
            connection = self._connection_pool.get_connection()

            with connection:
                cursor = connection.cursor()

                with cursor:
                    cursor.execute(
                        self.INSERT_EXPENSE_FILE,
                        (file_name, storage_type)
                    )
                    connection.commit()
                    return cursor.lastrowid

        except Error as e:
            self._logger.error(f"Problem with create_expense_file(): {e}")
            raise

        finally:
            if cursor:
                cursor.close()

            if "connection" in locals() and connection.is_connected():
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

            self._logger.info("Database connection pool created successfully.")

            return cnx_pool

        except Error as e:
            self._logger.error(
                f"Problem creating database connection pool: {e}"
            )
            raise
