"""
==========================================================
Project Health Stage
==========================================================
"""

from services.project_health_service import (
    ProjectHealthService
)


class ProjectHealthStage:

    def __init__(self):

        self.service = (

            ProjectHealthService()

        )

    def execute(

        self,

        recommendations,

        tickets

    ):

        return self.service.generate(

            sprint_metrics={

                "completion":72,

                "workload":81

            },

            recommendations=recommendations,

            tickets=tickets

        )