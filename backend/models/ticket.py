"""
==========================================================
File : ticket.py

Purpose:
Defines the Ticket model used throughout PACE.

Instead of passing multiple variables or
unstructured dictionaries, the application
passes Ticket objects.

These models also provide automatic validation
through Pydantic.

Author : Shravan Kumar N
Project : PACE
==========================================================
"""

# --------------------------------------------------------
# Imports
# --------------------------------------------------------

from typing import List, Optional

from pydantic import BaseModel


# --------------------------------------------------------
# Ticket Model
# --------------------------------------------------------

class TicketCreate(BaseModel):

    """
    Represents a ticket to be created
    in any Project Management tool.
    """

    title: str

    description: str

    employee: Optional[str] = None

    priority: str = "medium"

    acceptance_criteria: List[str] = []


# --------------------------------------------------------
# Ticket Response
# --------------------------------------------------------

class TicketResponse(BaseModel):

    """
    Standard response returned by
    every Project Management Provider.
    """

    issue_id: str

    issue_key: str

    status: str