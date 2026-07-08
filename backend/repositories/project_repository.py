"""
==========================================================
Project Repository
==========================================================
"""

from database.connection import DatabaseConnection


class ProjectRepository:

    def __init__(self):

        self.connection = DatabaseConnection.get_connection()

        self.cursor = self.connection.cursor()