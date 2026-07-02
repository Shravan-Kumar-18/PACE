"""
==========================================================
File : plane_provider.py

Purpose:
Implements the Project Management Provider
interface for Plane.

Author : Shravan Kumar N
Project : PACE
==========================================================
"""

# --------------------------------------------------------
# Imports
# --------------------------------------------------------

import requests
from .lexical_builder import LexicalBuilder
from datetime import datetime

from .base_provider import ProjectManagementProvider

from config.settings import (

    PLANE_API_KEY,

    PLANE_WORKSPACE,

    PLANE_PROJECT_ID

)


# --------------------------------------------------------
# Plane Provider
# --------------------------------------------------------
class PlaneProvider(ProjectManagementProvider):

    """
    Enterprise Plane Provider.

    Receives TicketSchema objects from
    TicketService and converts them into
    professional Plane issues.

    No LLM logic exists here.
    """

    # --------------------------------------------------
    # Constructor
    # --------------------------------------------------

    def __init__(self):

        self.api_key = PLANE_API_KEY

        self.workspace = PLANE_WORKSPACE

        self.project_id = PLANE_PROJECT_ID

        self.base_url = (

            f"https://api.plane.so/api/v1/"
            f"workspaces/{self.workspace}"

        )

        self.headers = {

            "x-api-key": self.api_key,

            "Content-Type": "application/json"

        }
    
    
    # --------------------------------------------------
    # Create Issue
    # --------------------------------------------------

    def create_issue(

        self,
        ticket

    ):

        """
        Creates a professional Agile Story
        inside Plane.
        """

        url = (

            f"{self.base_url}"
            f"/projects/{self.project_id}"
            f"/issues/"

        )
        description = LexicalBuilder.build(ticket)
        # ------------------------------------------------
# Normalize Priority for Plane
# ------------------------------------------------

        priority = ticket.priority.lower()

        priority_map = {

            "critical": "urgent",

            "high": "high",

            "medium": "medium",

            "low": "low"

        }

        priority = priority_map.get(

            priority,

            "medium"

        )
        

        payload = {

            "name": ticket.summary,

            "description": description,

            "priority": priority

        }
        import json
        print("\n========== LEXICAL PAYLOAD ==========")
        print(json.dumps(payload,indent=2))
        print("\n====================\n")

        response = requests.post(

            url,

            headers=self.headers,

            json=payload,

            timeout=30

        )

        if not response.ok:

            raise Exception(

                f"Plane API Error "

                f"{response.status_code}: "

                f"{response.text}"

            )

        issue = response.json()

        plane_url = (

            f"https://app.plane.so/"
            f"{self.workspace}"
            f"/projects/"
            f"{self.project_id}"
            f"/issues/"
            f"{issue['id']}"

        )

        return {

            "provider": "Plane",

            "issue_id": issue["id"],

            "ticket_id": f"PACE-{issue['sequence_id']}",

            "sequence_id": issue["sequence_id"],

            "summary": ticket.summary,

            "description": ticket.description,

            "business_value": ticket.business_value,

            "story_points": ticket.story_points,

            "priority": ticket.priority,

            "labels": ticket.labels,

            "assignee": ticket.assignee,

            "acceptance_criteria": ticket.acceptance_criteria,

            "plane_url": plane_url,

            "status": "Created",

            "created_at": datetime.now().isoformat()

        }

    # --------------------------------------------------
    # Create Multiple Issues
    # --------------------------------------------------

    def create_multiple_issues(

        self,

        tickets

    ):

        """
        Creates multiple TicketSchema
        objects inside Plane.
        """
        created = []

        for ticket in tickets:

            created.append(

            self.create_issue(ticket)

        )

        return created

    # --------------------------------------------------
    # Get Projects
    # --------------------------------------------------

    def get_projects(self):

        url = (

            f"{self.base_url}"

            f"/projects/"

        )

        response = requests.get(

            url,

            headers=self.headers,

            timeout=30

        )

        if not response.ok:

            raise Exception(

                f"Plane API Error "

                f"{response.status_code}: "

                f"{response.text}"

            )

        return response.json()

    # --------------------------------------------------
    # Get Issue
    # --------------------------------------------------

    def get_issue(

        self,

        issue_id

    ):

        url = (

            f"{self.base_url}"

            f"/projects/{self.project_id}"

            f"/issues/{issue_id}/"

        )

        response = requests.get(

            url,

            headers=self.headers,

            timeout=30

        )

        if not response.ok:

            raise Exception(

                f"Plane API Error "

                f"{response.status_code}: "

                f"{response.text}"

            )

        return response.json()

    # --------------------------------------------------
    # Update Issue
    # --------------------------------------------------

    def update_issue(

        self,

        issue_id,

        data

    ):

        url = (

            f"{self.base_url}"

            f"/projects/{self.project_id}"

            f"/issues/{issue_id}/"

        )

        response = requests.patch(

            url,

            headers=self.headers,

            json=data,

            timeout=30

        )

        if not response.ok:

            raise Exception(

                f"Plane API Error "

                f"{response.status_code}: "

                f"{response.text}"

            )

        return response.json()

    # --------------------------------------------------
    # Assign Issue
    # --------------------------------------------------

    def assign_issue(

        self,

        issue_id,

        assignee

    ):

        """
        Future implementation.

        Plane requires an internal
        User ID.

        PACE HR Mapping Agent will
        later convert employee names
        into Plane IDs automatically.
        """

        raise NotImplementedError(

            "Assign Issue is not implemented."

        )

    # --------------------------------------------------
    # Add Comment
    # --------------------------------------------------

    def add_comment(

        self,

        issue_id,

        comment

    ):

        raise NotImplementedError(

            "Add Comment is not implemented."

        )

    # --------------------------------------------------
    # Close Issue
    # --------------------------------------------------

    def close_issue(

        self,

        issue_id

    ):

        raise NotImplementedError(

            "Close Issue is not implemented."

        )

    # --------------------------------------------------
    # Provider Health
    # --------------------------------------------------

    def health(self):

        try:

            self.get_projects()

            return {

                "provider": "Plane",

                "workspace": self.workspace,

                "project": self.project_id,

                "status": "Connected"

            }

        except Exception as e:

            return {

                "provider": "Plane",

                "workspace": self.workspace,

                "project": self.project_id,

                "status": "Disconnected",

                "error": str(e)

            }