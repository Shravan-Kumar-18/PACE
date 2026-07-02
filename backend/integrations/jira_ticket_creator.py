"""
File: jira_ticket_creator.py

Purpose:
Creates mock JIRA tickets from
PACE recommendations.

Future:
Replace with actual JIRA API.
"""


def create_mock_tickets(workflow_results):
    """
    Converts workflow output
    into mock JIRA tickets.
    """

    tickets = []

    ticket_number = 101

    for task, recommendations in workflow_results.items():

        if len(recommendations) == 0:
            continue

        assigned_employee = (
            recommendations[0]["Employee"]
        )

        ticket = {

            "Ticket_ID":
                f"PACE-{ticket_number}",

            "Task":
                task,

            "Assignee":
                assigned_employee,

            "Status":
                "To Do"
        }

        tickets.append(ticket)

        ticket_number += 1

    return tickets