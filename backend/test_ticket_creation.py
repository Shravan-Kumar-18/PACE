"""
File: test_ticket_creation.py

Purpose:
Tests automatic ticket creation.
"""

from ingestion.transcript_loader import (
    load_transcript
)

from ingestion.employee_loader import (
    load_employees
)

from integrations.jira_loader import (
    load_jira_tasks
)

from integrations.workload_calculator import (
    calculate_workload
)

from integrations.jira_ticket_creator import (
    create_mock_tickets
)

from workflow.project_workflow import (
    process_project
)

# -------------------------
# Load transcript
# -------------------------

transcript = load_transcript(
    "data/transcripts/meeting_transcript.txt"
)

# -------------------------
# Load employees
# -------------------------

employees = load_employees(
    "data/employees/employees.csv"
)

# -------------------------
# Load JIRA
# -------------------------

jira_tasks = load_jira_tasks(
    "data/jira/jira_tasks.csv"
)

workload = calculate_workload(
    jira_tasks
)

# -------------------------
# Run workflow
# -------------------------

results = process_project(
    transcript,
    employees,
    workload
)

# -------------------------
# Create tickets
# -------------------------

tickets = create_mock_tickets(
    results
)

print("\nGENERATED TICKETS\n")

for ticket in tickets:

    print(
        f"{ticket['Ticket_ID']} | "
        f"{ticket['Task']} | "
        f"{ticket['Assignee']} | "
        f"{ticket['Status']}"
    )