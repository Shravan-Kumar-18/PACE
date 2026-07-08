"""
==========================================================
Workflow State Machine
==========================================================
"""

from workflow_engine.workflow_state import WorkflowState


class WorkflowStateMachine:

    def __init__(self):

        self.state = WorkflowState.MEETING_RECEIVED

    def transition(self, new_state):

        print(

            f"[STATE] "

            f"{self.state.value}"

            f" -> "

            f"{new_state.value}"

        )

        self.state = new_state

    def current_state(self):

        return self.state