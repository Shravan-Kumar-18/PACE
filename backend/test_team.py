"""
File: test_team.py

Purpose:
Tests complete team formation workflow.
"""

from ingestion.transcript_loader import (
    load_transcript
)
from agents.justification_agent import (
    generate_justification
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

from workflow.project_workflow import (
    process_project
)

from agents.team_formation_agent import (
    build_team
)

# ----------------------------------
# Load transcript
# ----------------------------------

transcript = load_transcript(
    "data/transcripts/meeting_transcript.txt"
)

# ----------------------------------
# Load employees
# ----------------------------------

employees = load_employees(
    "data/employees/employees.csv"
)

# ----------------------------------
# Load JIRA
# ----------------------------------

jira_tasks = load_jira_tasks(
    "data/jira/jira_tasks.csv"
)

# ----------------------------------
# Calculate workload
# ----------------------------------

workload = calculate_workload(
    jira_tasks
)

# ----------------------------------
# Run workflow
# ----------------------------------

workflow_results = process_project(
    transcript,
    employees,
    workload
)

# ----------------------------------
# Build project team
# ----------------------------------

team = build_team(
    workflow_results
)

# ----------------------------------
# Print final team
# ----------------------------------

print("\nPROJECT TEAM\n")

for role, employee in team.items():

    print("\n" + "=" * 50)

    print(
        f"\nROLE: {role}"
    )

    print(
        f"ASSIGNED TO: {employee}"
    )

    justification = (
        generate_justification(
            employee,
            employees,
            workload
        )
    )

    print("\nWHY SELECTED?\n")

    for key, value in justification.items():

        print(
            f"{key}: {value}"
        )