"""
==========================================================
File : ticket_service.py

Purpose:
Generic Ticket Service.

Consumes TicketSchema objects and forwards
them to the configured Project Management
provider.

Converts provider responses into the format
expected by the PACE frontend.

Author : Shravan Kumar N
Project : PACE
==========================================================
"""

# --------------------------------------------------------
# Imports
# --------------------------------------------------------

from integrations.project_management.provider_factory import (
    get_pm_provider
)

from models.ticket_schema import TicketSchema


# --------------------------------------------------------
# Ticket Service
# --------------------------------------------------------

class TicketService:

    """
    Provider-independent Ticket Service.

    Internally uses TicketSchema but returns
    frontend-compatible ticket objects.
    """

    def __init__(self):

        self.provider = get_pm_provider()

    # ----------------------------------------------------
    # Create Single Ticket
    # ----------------------------------------------------
    def create_ticket(self,ticket: TicketSchema):
        return self.provider.create_issue(ticket)

    # ----------------------------------------------------
    # Create Multiple Tickets
    # ----------------------------------------------------
    def create_multiple_tickets(self, tickets):
        created = []
        for ticket in tickets:
            created.append(self.create_ticket(ticket))

        return created


# --------------------------------------------------------
# Backward Compatibility
# --------------------------------------------------------

_service = TicketService()


def create_project_ticket(

    ticket: TicketSchema

):

    """
    Backward compatible helper.
    """

    return _service.create_ticket(

        ticket

    )