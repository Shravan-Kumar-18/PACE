"""
==========================================================
Ticket Node

Author : Shravan Kumar N
==========================================================
"""

from agents.ticket_generation_agent import (

    generate_ticket

)


def ticket_node(state):

    generated_tickets = []

    acceptance = []

    tasks = state["tasks"]

    for line in tasks.split("\n"):

        if "Task:" not in line:

            continue

        task = (

            line.split("|")[0]

            .replace("Task:", "")

            .strip()

        )

        ticket = generate_ticket(

            task

        )

        ticket.priority = ticket.priority.lower()

        generated_tickets.append(

            ticket

        )

        acceptance.append(

            {

                "Task": ticket.summary,

                "Acceptance_Criteria":

                    "\n".join(

                        ticket.acceptance_criteria

                    )

            }

        )

    state["generated_tickets"] = generated_tickets

    state["acceptance_criteria"] = acceptance

    return state