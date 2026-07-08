"""
==========================================================
Workflow Executor

Coordinates all workflow stages.
==========================================================
"""

from workflow_engine.workflow_context import (
    WorkflowContext
)

from workflow_engine.workflow_state_machine import (
    WorkflowStateMachine
)


class WorkflowExecutor:

    def __init__(self):

        self.context = WorkflowContext()

        self.state_machine = WorkflowStateMachine()

    def execute(self):

        """
        Full workflow execution.

        (Implementation comes next.)
        """

        pass