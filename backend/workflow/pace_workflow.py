"""
==========================================================
File : pace_workflow.py

Purpose:
Master workflow of the PACE system.

Audio Transcript
        ↓
Meeting Summary
        ↓
Task Extraction
        ↓
Employee Recommendation
        ↓
Enterprise Ticket Generation
        ↓
Ticket Service
        ↓
Frontend JSON

Author : Shravan Kumar N
Project : PACE
==========================================================
"""

# -------------------------------------------------------
# Imports
# -------------------------------------------------------

from agents.summary_agent import generate_summary

from agents.task_extraction_agent import extract_tasks

from agents.ticket_generation_agent import (
    generate_ticket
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

from recommendation.recommendation_engine import (
    recommend_employees
)
from dataclasses import asdict


# -------------------------------------------------------
# Main Workflow
# -------------------------------------------------------

def run_pace_workflow(

    transcript

):

    """
    Executes the complete PACE workflow.
    """

    # ---------------------------------------------------
    # Summary
    # ---------------------------------------------------

    summary = generate_summary(

        transcript

    )

    # ---------------------------------------------------
    # Task Extraction
    # ---------------------------------------------------

    tasks = extract_tasks(

        transcript

    )

    # ---------------------------------------------------
    # Employee Data
    # ---------------------------------------------------

    employees = load_employees(

        "data/employees/employees.csv"

    )

    jira_tasks = load_jira_tasks(

        "data/jira/jira_tasks.csv"

    )

    workload = calculate_workload(

        jira_tasks

    )

    # ---------------------------------------------------
    # Containers
    # ---------------------------------------------------

    recommendations = {}

    acceptance_criteria = []

    tickets_to_create = []

    # ---------------------------------------------------
    # Process Every Task
    # ---------------------------------------------------

    for line in tasks.split("\n"):

        if "Task:" not in line:

            continue

        task = (

            line.split("|")[0]

            .replace("Task:", "")

            .strip()

        )

        # -----------------------------------------------
        # Employee Recommendation
        # -----------------------------------------------

        ranked = recommend_employees(

            task,

            employees,

            workload

        )

        recommendations[task] = ranked

        # -----------------------------------------------
        # Generate Enterprise Ticket
        # -----------------------------------------------

        ticket = generate_ticket(

            task

        )

        # -----------------------------------------------
        # Assign Recommended Employee
        # -----------------------------------------------

        if ranked:

            ticket.assignee = ranked[0]["Employee"]

        # -----------------------------------------------
        # Normalize Priority
        # -----------------------------------------------

        ticket.priority = ticket.priority.lower()

        # -----------------------------------------------
        # Frontend Acceptance Criteria
        # -----------------------------------------------

        acceptance_criteria.append(

            {

                "Task":

                    ticket.summary,

                "Acceptance_Criteria":

                    "\n".join(

                        ticket.acceptance_criteria

                    )

            }

        )

        tickets_to_create.append(

            ticket

        )

    # ---------------------------------------------------
    # Ticket Service
    # ---------------------------------------------------



    # ---------------------------------------------------
    # Final Response
    # ---------------------------------------------------
    return {

    "summary": summary,

    "tasks": tasks,

    "recommendations": recommendations,

    "acceptance_criteria": acceptance_criteria,

    "generated_tickets": [

        asdict(ticket)

        for ticket in tickets_to_create

    ],
    "tickets": [],

    "plane_tickets": [],

    "plane_connected": False

}