"""
==========================================================
Task Stage

Extracts action items.

Author : Shravan Kumar N
==========================================================
"""

from agents.task_extraction_agent import (
    extract_tasks
)


class TaskStage:

    def execute(

        self,

        transcript

    ):

        return extract_tasks(

            transcript

        )