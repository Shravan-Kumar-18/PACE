"""
==========================================================
File : approval_service.py

Purpose:
Handles manager approval and creates
project management tickets only after
approval.

Author : Shravan Kumar N
Project : PACE
==========================================================
"""

# --------------------------------------------------------
# Imports
# --------------------------------------------------------

from models.ticket_schema import TicketSchema

from services.ticket_service import TicketService


# --------------------------------------------------------
# Service
# --------------------------------------------------------

ticket_service = TicketService()


# --------------------------------------------------------
# Approve Ticket
# --------------------------------------------------------

def approve_ticket(ticket_data: dict):

    """
    Converts the received JSON into a
    TicketSchema object and pushes it
    to the configured PM tool.
    """

    ticket = TicketSchema(**ticket_data)

    created = ticket_service.create_ticket(ticket)

    return created