"""
File: llm_provider.py

Purpose:
Acts as the single gateway between PACE and any LLM.

Current Provider:
Ollama (Qwen3)

Future:
Azure OpenAI
Gemini
OpenAI

Only this file needs to change when
switching LLM providers.
"""

from ollama import chat

# Change this if you use another Ollama model
MODEL_NAME = "qwen3:8b"


def get_llm_response(prompt):

    response = chat(
        model=MODEL_NAME,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response["message"]["content"]