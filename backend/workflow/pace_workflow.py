"""
PACE Workflow

Legacy wrapper.

Author : Shravan Kumar N
Project : PACE
"""

from graph.graph_runner import (
    GraphRunner
)


_runner = GraphRunner()


def run_pace_workflow(file_path):

    """
    Legacy compatibility wrapper.
    """

    return _runner.run(file_path)