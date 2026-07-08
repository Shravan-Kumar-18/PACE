"""
==========================================================
File : project.py

Purpose:
Represents a software project managed
inside PACE.

Author : Shravan Kumar N
==========================================================
"""

from dataclasses import dataclass


@dataclass
class Project:

    id: int | None

    name: str

    description: str

    manager: str

    status: str

    current_sprint: int

    completion_percentage: float
