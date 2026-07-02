"""
File: transcription_agent.py

Purpose:
Transcribe meeting audio/video using Whisper.
"""
import os

# -------------------------------
# Portable FFmpeg
# -------------------------------

PROJECT_ROOT = os.path.abspath(
    os.path.join(
        os.path.dirname(__file__),
        "..",
        ".."
    )
)

FFMPEG_BIN = os.path.join(
    PROJECT_ROOT,
    "ffmpeg",
    "bin"
)

os.environ["PATH"] = FFMPEG_BIN + os.pathsep + os.environ["PATH"]
import whisper

model = whisper.load_model("base")
print("PROJECT_ROOT:", PROJECT_ROOT)
print("FFMPEG_BIN:", FFMPEG_BIN)
print("Exists:", os.path.exists(FFMPEG_BIN))
print(
    "FFmpeg:",
    os.path.exists(
        os.path.join(
            FFMPEG_BIN,
            "ffmpeg.exe"
        )
    )
)

def transcribe_audio(audio_path):
    """
    Transcribes audio or video.

    Supported:
    - wav
    - mp3
    - m4a
    - mp4
    - mov
    - mkv
    - webm
    """

    result = model.transcribe(
        audio_path,
        fp16=False
    )

    return result["text"]