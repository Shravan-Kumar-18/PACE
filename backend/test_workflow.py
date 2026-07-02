"""
File: test_workflow.py

Purpose:
Tests full PACE workflow.
"""
from integrations.jira_loader import (
    load_jira_tasks
)

from integrations.workload_calculator import (
    calculate_workload
)
from ingestion.transcript_loader import (
    load_transcript
)

from ingestion.employee_loader import (
    load_employees
)

from workflow.project_workflow import (
    process_project
)

# -----------------------------
# Load transcript
# -----------------------------
transcript = load_transcript(
    "data/transcripts/meeting_transcript.txt"
)

# -----------------------------
# Load employees
# -----------------------------
employees = load_employees(
    "data/employees/employees.csv"
)
# -----------------------------
# Load JIRA Tasks
# -----------------------------

jira_tasks = load_jira_tasks(
    "data/jira/jira_tasks.csv"
)

# -----------------------------
# Calculate workload
# -----------------------------

workload = calculate_workload(
    jira_tasks
)
# -----------------------------
# Run workflow
# -----------------------------
results = process_project(
    transcript,
    employees,
    workload
)

# -----------------------------
# Print output
# -----------------------------
print("\nFINAL RECOMMENDATIONS\n")

for task, recommendations in results.items():

    print("\n")
    print("=" * 50)

    print(
        f"\nTASK: {task}\n"
    )

    for employee in recommendations[:3]:

        print(
            f"{employee['Employee']} "
            f"(Score={employee['Score']})"
        )