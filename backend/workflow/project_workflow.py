"""
File: project_workflow.py

Purpose:
PACE end-to-end workflow.

Transcript
    ↓
Summary
    ↓
Task Extraction
    ↓
Employee Recommendation
    ↓
Acceptance Criteria
    ↓
Ticket Generation
"""

# -----------------------------------
# Agents
# -----------------------------------

from agents.summary_agent import (
    generate_summary
)

from agents.task_extraction_agent import (
    extract_tasks
)

from agents.acceptance_criteria_agent import (
    generate_acceptance_criteria
)

from agents.ticket_generation_agent import (
    generate_ticket_payload
)

# -----------------------------------
# Recommendation Engine
# -----------------------------------

from recommendation.recommendation_engine import (
    recommend_employees
)


def process_project(
        transcript,
        employees_df,
        workload_dict
):
    """
    Executes complete PACE workflow.
    """

    # -----------------------------------
    # STEP 1
    # Meeting Summary
    # -----------------------------------

    summary = generate_summary(
        transcript
    )

    # -----------------------------------
    # STEP 2
    # Task Extraction
    # -----------------------------------

    extracted_tasks = extract_tasks(
        transcript
    )

    print("\nTASKS FOUND\n")
    print(extracted_tasks)

    task_lines = extracted_tasks.split("\n")

    recommendations = {}

    acceptance_criteria = []

    tickets = []

    ticket_counter = 101

    # -----------------------------------
    # STEP 3
    # Process Every Task
    # -----------------------------------

    for task_line in task_lines:

        task_line = task_line.strip()

        if task_line == "":
            continue

        if "Task:" not in task_line:
            continue

        # -------------------------------
        # Extract Task Name
        # -------------------------------

        task_name = (

            task_line

            .split("|")[0]

            .replace(
                "Task:",
                ""
            )

            .strip()

        )

        # -------------------------------
        # Employee Recommendation
        # -------------------------------

        recommended_people = (

            recommend_employees(

                task_name,

                employees_df,

                workload_dict

            )

        )

        recommendations[
            task_name
        ] = recommended_people

        # -------------------------------
        # Acceptance Criteria
        # -------------------------------

        criteria = (

            generate_acceptance_criteria(
                task_name
            )

        )

        acceptance_criteria.append(

            {

                "Task":
                task_name,

                "Acceptance_Criteria":
                criteria

            }

        )

        # -------------------------------
        # Ticket Generation
        # -------------------------------

        ticket = (

            generate_ticket_payload(

                ticket_counter - 100,

                task_name,

                recommended_people[0],

                criteria

            )

        )

        tickets.append(
            ticket
        )

        ticket_counter += 1

    # -----------------------------------
    # Final Response
    # -----------------------------------

    return {

        "summary":

        summary,

        "tasks":

        extracted_tasks,

        "recommendations":

        recommendations,

        "acceptance_criteria":

        acceptance_criteria,

        "tickets":

        tickets

    }