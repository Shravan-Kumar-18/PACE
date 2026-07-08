"""
==========================================================
Workflow Context

Carries data between workflow stages.
==========================================================
"""


class WorkflowContext:

    def __init__(self):

        self.transcript = None

        self.summary = None

        self.tasks = None

        self.recommendations = None

        self.tickets = None

        self.project_health = None

        self.sprint_plan = None

        self.executive_decision = None

        self.errors = []