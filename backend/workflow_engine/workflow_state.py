"""
==========================================================
File : workflow_state.py

Purpose:
Defines the lifecycle states of a meeting
workflow.

Author : Shravan Kumar N
Project : PACE
==========================================================
"""

from enum import Enum


class WorkflowState(Enum):

    MEETING_RECEIVED = "Meeting Received"

    TRANSCRIPTION_COMPLETED = "Transcription Completed"

    SUMMARY_GENERATED = "Summary Generated"

    TASKS_EXTRACTED = "Tasks Extracted"

    RECOMMENDATIONS_READY = "Recommendations Ready"

    SPRINT_PLANNED = "Sprint Planned"

    MANAGER_REVIEW = "Manager Review"

    APPROVED = "Approved"

    JIRA_SYNCED = "JIRA Synced"

    COMPLETED = "Completed"

    FAILED = "Failed"