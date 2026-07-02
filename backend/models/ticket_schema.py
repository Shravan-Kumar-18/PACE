"""
==========================================================
File : ticket_schema.py

Purpose:
Defines the standard ticket model used
throughout PACE.

This model is provider-independent.

Plane, Jira and Azure DevOps all consume
this schema.

Author : Shravan Kumar N
Project : PACE
==========================================================
"""

from dataclasses import dataclass, field


@dataclass
class TicketSchema:

    summary: str

    description: str

    business_value: str

    story_points: int

    priority: str

    assignee: str

    labels: list[str] = field(default_factory=list)

    acceptance_criteria: list[str] = field(default_factory=list)