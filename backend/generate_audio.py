import pyttsx3

text = """
Good morning everyone.

Today we are discussing the PACE project for internal project management automation.

The first task is to develop backend APIs for transcript processing and workflow orchestration. Shravan will take ownership of this task.

The second task is to build the React dashboard. Priya will be responsible.

The third task is ticket management integration. Ravi will own this task.

The fourth task is system testing and validation. Kumar will handle testing.

The overall project timeline is four weeks.
"""

engine = pyttsx3.init()

engine.save_to_file(
    text,
    "sample.wav"
)

engine.runAndWait()

print(
    "Audio generated successfully."
)