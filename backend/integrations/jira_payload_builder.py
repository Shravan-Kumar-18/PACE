"""
File: jira_payload_builder.py

Purpose:
Convert approved tasks
into Jira-ready payloads.
"""


def build_jira_payload(

        task,

        employee,

        acceptance_criteria

):

    return {

        "summary":
        task,

        "assignee":
        employee,

        "description":
        acceptance_criteria,

        "priority":
        "Medium",

        "status":
        "Ready"

    }