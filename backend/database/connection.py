"""
==========================================================
File : connection.py

Purpose:
Provides a centralized SQLite database connection
for the entire PACE application.

Author : Shravan Kumar N
Project : PACE
==========================================================
"""

import sqlite3
from pathlib import Path


DATABASE_NAME = "pace.db"

DATABASE_PATH = Path(__file__).parent / DATABASE_NAME


class DatabaseConnection:

    """
    Singleton SQLite Connection.
    """

    _connection = None

    @classmethod
    def get_connection(cls):

        if cls._connection is None:

            cls._connection = sqlite3.connect(

                DATABASE_PATH,

                check_same_thread=False

            )

            cls._connection.row_factory = sqlite3.Row

        return cls._connection