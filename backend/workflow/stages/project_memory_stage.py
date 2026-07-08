"""
==========================================================
Project Memory Stage
==========================================================
"""

from repositories.project_memory_repository import (
    ProjectMemoryRepository
)


class ProjectMemoryStage:

    def __init__(self):

        self.repository = (

            ProjectMemoryRepository()

        )

    def execute(

        self,

        meeting_id,

        summary,

        tickets

    ):

        self.repository.save(

            {

                "meeting_id":meeting_id,

                "summary":summary,

                "tasks":tickets

            }

        )