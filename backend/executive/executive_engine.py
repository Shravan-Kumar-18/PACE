"""
==========================================================
File : executive_engine.py

Purpose:
Combines outputs from all AI engines
to produce a single executive decision.

Author : Shravan Kumar N
Project : PACE
==========================================================
"""


class ExecutiveEngine:

    """
    Enterprise Executive AI Engine.
    """

    def evaluate(

        self,

        project_health,

        sprint_plan,

        impact,

        recommendation

    ):

        decision = "Approve"

        priority = "Normal"

        confidence = recommendation.get(

            "confidence",

            80

        )

        reasons = []

        # ------------------------------------
        # Project Health
        # ------------------------------------

        if project_health.overall_health == "Critical":

            decision = "Review"

            priority = "High"

            reasons.append(

                "Project health is critical."

            )

        elif project_health.overall_health == "At Risk":

            reasons.append(

                "Project health requires attention."

            )

        # ------------------------------------
        # Sprint
        # ------------------------------------

        if sprint_plan["decision"] == "Next Sprint":

            decision = "Move"

            priority = "Medium"

            reasons.append(

                "Current sprint capacity exceeded."

            )

        # ------------------------------------
        # Impact
        # ------------------------------------

        if impact["impact_level"] == "High":

            decision = "Review"

            priority = "High"

            reasons.append(

                "High project impact predicted."

            )

        return {

            "decision": decision,

            "priority": priority,

            "confidence": confidence,

            "reasons": reasons

        }