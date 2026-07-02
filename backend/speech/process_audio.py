"""
==========================================================
File : process_audio.py

Purpose:
Processes a meeting recording.

Pipeline

Audio
    ↓
Whisper Transcription
    ↓
Transcript Cleaning
    ↓
PACE Workflow
    ↓
Frontend JSON

This file should ONLY deal with
speech processing.

All business logic is delegated to
workflow/pace_workflow.py.

Author : Shravan Kumar N
Project : PACE
==========================================================
"""

# --------------------------------------------------------
# Imports
# --------------------------------------------------------

import traceback

from speech.transcription_agent import (
    transcribe_audio
)

from speech.transcript_cleaner import (
    clean_transcript
)

from workflow.pace_workflow import (
    run_pace_workflow
)

from ingestion.employee_loader import (
    load_employees
)


# --------------------------------------------------------
# Main Function
# --------------------------------------------------------

def process_audio(file_path):

    """
    Process a meeting recording.

    Parameters
    ----------
    file_path : str

    Returns
    -------
    dict
    """

    try:

        print("\n=====================================")
        print("PACE PIPELINE STARTED")
        print("=====================================\n")

        # -----------------------------------
        # Step 1
        # Speech → Text
        # -----------------------------------

        transcript = transcribe_audio(file_path)

        print("✓ Audio Transcribed")

        # -----------------------------------
        # Step 2
        # Load Employee Directory
        # -----------------------------------

        employees_df = load_employees(
            "data/employees/employees.csv"
        )

        # -----------------------------------
        # Step 3
        # Transcript Cleaning
        # -----------------------------------

        cleaned_transcript = clean_transcript(
            transcript,
            employees_df
        )

        print("✓ Transcript Cleaned")

        # -----------------------------------
        # Step 4
        # Run Complete Workflow
        # -----------------------------------

        results = run_pace_workflow(
            cleaned_transcript
        )

        print("✓ AI Workflow Completed")

        # -----------------------------------
        # Ensure required keys exist
        # -----------------------------------

        if results is None:
            results = {}

        results.setdefault("summary", "")
        results.setdefault("tasks", "")
        results.setdefault("recommendations", {})
        results.setdefault("acceptance_criteria", [])
        results.setdefault("tickets", [])
        results.setdefault("plane_tickets", [])
        results.setdefault("plane_connected", False)

        # -----------------------------------
        # Add cleaned transcript
        # -----------------------------------

        results["cleaned_transcript"] = cleaned_transcript

        print("\n=====================================")
        print("PACE PIPELINE COMPLETED")
        print("=====================================\n")

        return results

    except Exception:

        print("\n=====================================")
        print("PACE PIPELINE FAILED")
        print("=====================================\n")

        traceback.print_exc()

        raise