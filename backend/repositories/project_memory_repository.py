from database.connection import DatabaseConnection
from repositories.base_repository import BaseRepository
import json


class ProjectMemoryRepository(BaseRepository):

    def __init__(self):

        self.connection = DatabaseConnection.get_connection()

        self.cursor = self.connection.cursor()

    def save(self, memory):

        self.cursor.execute("""

        INSERT INTO project_memory(

            meeting_id,

            summary,

            tasks,

            created_at

        )

        VALUES(?,?,?,datetime('now'))

        """,(

            memory["meeting_id"],

            memory["summary"],

            json.dumps(memory["tasks"])

        ))

        self.connection.commit()

    def get_recent(self, limit=5):

        rows=self.cursor.execute("""

        SELECT *

        FROM project_memory

        ORDER BY id DESC

        LIMIT ?

        """,(limit,)).fetchall()

        return [dict(r) for r in rows]

    def get_all(self):

        return self.get_recent(100)

    def get_by_id(self,id):

        pass

    def update(self,e):

        pass

    def delete(self,id):

        pass