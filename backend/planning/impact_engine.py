"""
==========================================================
File : impact_engine.py

Purpose:
Calculates overall project impact
of approving a work item.

Author : Shravan Kumar N
Project : PACE
==========================================================
"""


class ImpactEngine:

    """
    Calculates project impact.
    """

    def evaluate(

        self,

        sprint_plan,

        dependency_analysis,

        project_health

    ):

        score = 0

        impacts = []

        # -----------------------------
        # Sprint Capacity
        # -----------------------------

        if sprint_plan["decision"] == "Next Sprint":

            score += 25

            impacts.append(

                "Task cannot fit into current sprint."

            )

        # -----------------------------
        # Dependency
        # -----------------------------

        affected = dependency_analysis.get(

            "affected_count",

            0

        )

        if affected > 0:

            score += affected * 10

            impacts.append(

                f"{affected} dependent task(s) affected."

            )

        # -----------------------------
        # Project Health
        # -----------------------------

        health = project_health.overall_health

        if health == "Critical":

            score += 40

            impacts.append(

                "Project health already critical."

            )

        elif health == "At Risk":

            score += 20

            impacts.append(

                "Project health is at risk."

            )

        # -----------------------------
        # Final Level
        # -----------------------------

        if score < 20:

            level = "Low"

        elif score < 50:

            level = "Medium"

        else:

            level = "High"

        return {

            "impact_score": score,

            "impact_level": level,

            "impacts": impacts

        }