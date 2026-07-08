"""
==========================================================
Dependency Analyzer

Author : Shravan Kumar N
==========================================================
"""


class DependencyAnalyzer:

    """
    Performs dependency analysis.
    """

    def analyze(

        self,

        graph,

        selected_task

    ):

        affected = graph.get_dependents(

            selected_task

        )

        return {

            "task": selected_task,

            "affected_tasks": affected,

            "affected_count": len(

                affected

            )

        }