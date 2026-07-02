"""
File: ticket_request.py
"""

from pydantic import BaseModel


class TicketRequest(
    BaseModel
):

    task: str

    assignee: str

    acceptance_criteria: str