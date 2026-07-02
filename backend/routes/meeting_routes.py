"""
==========================================================
File : meeting_routes.py

Purpose:
Provides all Meeting Processing APIs.

Responsibilities
----------------

• Upload meeting audio
• Process meeting recording
• Process transcript
• Execute complete PACE workflow

This router is responsible only for
meeting-related operations.

Author : Shravan Kumar N
Project : PACE
==========================================================
"""

# --------------------------------------------------------
# Imports
# --------------------------------------------------------

from fastapi import APIRouter
from fastapi import UploadFile
from fastapi import File
from fastapi import HTTPException

from speech.process_audio import process_audio

from workflow.pace_workflow import (
    run_pace_workflow
)

from models.transcript_request import (
    TranscriptRequest
)

import os

# --------------------------------------------------------
# Router
# --------------------------------------------------------

router = APIRouter()

# --------------------------------------------------------
# Process Meeting Audio
# --------------------------------------------------------

@router.post(
    "/process-meeting-audio"
)
async def process_meeting_audio(
    file: UploadFile = File(...)
):

    try:

        os.makedirs(
            "recordings",
            exist_ok=True
        )

        file_path = (

            f"recordings/{file.filename}"

        )

        with open(

            file_path,

            "wb"

        ) as buffer:

            buffer.write(

                await file.read()

            )

        results = process_audio(

            file_path

        )

        return results

    except Exception as e:

        raise HTTPException(

            status_code=500,

            detail=str(e)

        )


# --------------------------------------------------------
# Process Transcript
# --------------------------------------------------------

@router.post(
    "/process-transcript"
)
def process_transcript(

    request: TranscriptRequest

):

    try:

        return run_pace_workflow(

            request.transcript

        )

    except Exception as e:

        raise HTTPException(

            status_code=500,

            detail=str(e)

        )


# --------------------------------------------------------
# Run PACE Workflow
# --------------------------------------------------------

@router.post(
    "/run-pace"
)
def run_pace(

    request: TranscriptRequest

):

    """
    Alias endpoint.

    Executes the full PACE
    workflow using a transcript.
    """

    try:

        return run_pace_workflow(

            request.transcript

        )

    except Exception as e:

        raise HTTPException(

            status_code=500,

            detail=str(e)

        )