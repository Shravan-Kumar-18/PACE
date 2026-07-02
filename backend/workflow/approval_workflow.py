"""
File: approval_workflow.py

Purpose:
Manage approval states
before Jira ticket creation.
"""


class ApprovalWorkflow:

    def __init__(self):

        self.status = "Pending"

    def approve(self):

        self.status = "Approved"

    def reject(self):

        self.status = "Rejected"

    def get_status(self):

        return self.status