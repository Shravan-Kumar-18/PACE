"""
==========================================================
Recommendation Stage

Author : Shravan Kumar N
==========================================================
"""

from recommendation.recommendation_engine import (
    recommend_employees
)


class RecommendationStage:

    def execute(

        self,

        task,

        employees,

        workload

    ):

        return recommend_employees(

            task,

            employees,

            workload

        )