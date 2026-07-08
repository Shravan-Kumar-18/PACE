"""
==========================================================
Knowledge Graph Builder

Builds a project knowledge graph from
stored memories.

Author : Shravan Kumar N
Project : PACE
==========================================================
"""


class KnowledgeGraphBuilder:

    """
    Builds a lightweight project
    knowledge graph.
    """

    def __init__(self):

        pass

    # --------------------------------------------------

    def build(self, memories):

        graph = {

            "tasks": {},

            "employees": {},

            "blockers": {},

            "decisions": {},

            "sprints": {}

        }

        for memory in memories:

            # ----------------------------------
            # Sprint
            # ----------------------------------

            graph["sprints"].setdefault(

                memory.sprint,

                []

            ).append(memory)

            # ----------------------------------
            # Tasks
            # ----------------------------------

            for task in memory.tasks:

                graph["tasks"].setdefault(

                    task,

                    []

                ).append(

                    {

                        "meeting": memory.meeting_id,

                        "sprint": memory.sprint,

                        "summary": memory.summary,

                        "project": memory.project

                    }

                )

            # ----------------------------------
            # Decisions
            # ----------------------------------

            for decision in memory.decisions:

                graph["decisions"].setdefault(

                    decision,

                    []

                ).append(memory)

            # ----------------------------------
            # Blockers
            # ----------------------------------

            for blocker in memory.blockers:

                graph["blockers"].setdefault(

                    blocker,

                    []

                ).append(memory)

        return graph