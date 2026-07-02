"""
File: transcript_cleaner.py

Purpose:
Uses LLM to correct
speech-to-text mistakes.
"""

from llm.llm_provider import (
    get_llm_response
)


def clean_transcript(
        transcript,
        employees_df
):

    employee_list = ", ".join(
        employees_df["Employee"]
        .tolist()
    )

    prompt = f"""
You are a transcript correction engine.

Employee Directory:
{employee_list}

Project Vocabulary:

Backend APIs
React Dashboard
FastAPI
LangGraph
GenAI
JIRA
Acceptance Criteria

TASK:

Correct:
- employee names
- technical terms
- project terminology

IMPORTANT RULES:

- Return ONLY the corrected transcript.
- Do NOT explain.
- Do NOT add headings.
- Do NOT add bullet points.
- Do NOT repeat the employee directory.
- Do NOT repeat project vocabulary.
- Do NOT summarize.
- Output must start with the first sentence of the transcript.

Transcript:

{transcript}
"""

    cleaned = (
        get_llm_response(
            prompt
        )
    )
    if "Transcript:" in cleaned:
        cleaned = cleaned.split(
            "Transcript:"
        )[-1].strip()

    return cleaned