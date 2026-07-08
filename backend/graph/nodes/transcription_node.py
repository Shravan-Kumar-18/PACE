"""
Speech → Text Node
"""

from speech.transcription_agent import (
    transcribe_audio
)


def transcription_node(state):

    state["transcript"] = transcribe_audio(

        state["audio_path"]

    )

    return state