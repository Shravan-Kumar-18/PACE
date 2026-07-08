"""
==========================================================
Transcript Cleaning Node

Author : Shravan Kumar N
Project : PACE
==========================================================
"""

from speech.transcript_cleaner import (
    clean_transcript
)


def cleaning_node(state):

    """
    Cleans the meeting transcript.
    """

    state["cleaned_transcript"] = clean_transcript(

        state["transcript"],

        state["employees"]

    )

    return state