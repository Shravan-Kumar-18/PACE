"""
==========================================================
Ticket Stage

Generates enterprise ticket.

Author : Shravan Kumar N
==========================================================
"""

from agents.ticket_generation_agent import (
    generate_ticket
)


class TicketStage:

    def execute(

        self,

        task

    ):

        return generate_ticket(

            task

        )