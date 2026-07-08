"""
==========================================================
Summary Stage

Generates meeting summary.

Author : Shravan Kumar N
==========================================================
"""

from agents.summary_agent import generate_summary


class SummaryStage:

    def execute(

        self,

        transcript

    ):

        return generate_summary(

            transcript

        )