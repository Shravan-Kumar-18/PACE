"""
==========================================================
Project Memory Node

Purpose:
Stores the meeting outcome
inside long-term memory.

Author : Shravan Kumar N
Project : PACE
==========================================================
"""

from memory.project_memory_engine import (
    ProjectMemoryEngine
)

from memory.memory_models import (
    MemoryRecord
)

engine = ProjectMemoryEngine()


def project_memory_node(state):

    """
    Stores project memory.
    """

    record = MemoryRecord(

        meeting_id=state["meeting_id"],

        meeting_date=state["meeting_date"],

        summary=state["summary"],

        tasks=[

        ticket.summary

        for ticket in state["generated_tickets"]

        ]

    )

    engine.store(

        record

    )

    return state