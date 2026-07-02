"""
==========================================================
File : approval_routes.py

Purpose:
Routes responsible for manager approval.

Author : Shravan Kumar N
Project : PACE
==========================================================
"""

# --------------------------------------------------------
# Imports
# --------------------------------------------------------

from fastapi import APIRouter

from services.approval_service import (
    approve_ticket
)

# --------------------------------------------------------
# Router
# --------------------------------------------------------

router = APIRouter(
    prefix="/approval",
    tags=["Approval"]
)

# --------------------------------------------------------
# Approve Ticket
# --------------------------------------------------------

@router.post("/approve")
def approve(ticket: dict):
    """
    Receives a TicketSchema JSON from
    the frontend and creates a ticket
    in the configured Project
    Management tool.
    """

    created_ticket = approve_ticket(ticket)

    return {

        "success": True,

        "ticket": created_ticket

    }