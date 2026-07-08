"""
==========================================================
Context Retriever

Retrieves relevant project history
before every meeting.

Author : Shravan Kumar N
Project : PACE
==========================================================
"""

from memory.project_memory_engine import (
    ProjectMemoryEngine
)


class ContextRetriever:

    def __init__(self):

        self.memory = ProjectMemoryEngine()

    # --------------------------------------------

    def retrieve(

        self,

        project

    ):

        graph = self.memory.build_knowledge_graph()

        return {

            "knowledge_graph": graph,

            "recent_memories":

                self.memory.load_all()

        }