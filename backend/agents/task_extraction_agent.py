"""
File: task_extraction_agent.py

Purpose:
Extracts actionable project tasks from
meeting transcripts.

Output:
Structured task list that can later
be assigned to employees and pushed
to JIRA.
"""

# Import centralized LLM access
from llm.llm_provider import get_llm_response


def extract_tasks(transcript):
    """
    Converts transcript into
    structured project tasks.
    """

    prompt = f"""
You are an AI Project Coordinator.

Analyze the transcript and identify project tasks.

Rules:

1. Return ONLY task information.
2. Do not explain reasoning.
3. One task per line.
4. If owner is known, mention it.
5. If owner is unknown, write Unassigned.

Format:

Task: <task name> | Owner: <owner>

Transcript:

{transcript}
"""

    tasks = get_llm_response(prompt)

    return tasks