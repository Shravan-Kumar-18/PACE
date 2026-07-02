"""
==========================================================
File : base_provider.py

Purpose:
Defines the abstract interface that every
Project Management integration must implement.

This allows PACE to support multiple project
management tools (Plane, Jira, Azure DevOps, etc.)
without changing the rest of the application.

Future providers only need to implement this interface.

Author : Shravan Kumar N
Project : PACE
==========================================================
"""

# --------------------------------------------------------
# Imports
# --------------------------------------------------------

from abc import ABC, abstractmethod


# --------------------------------------------------------
# Abstract Base Class
# --------------------------------------------------------

class ProjectManagementProvider(ABC):

    """
    Every Project Management provider must
    implement these methods.

    Example:

    PlaneProvider(ProjectManagementProvider)

    JiraProvider(ProjectManagementProvider)

    AzureDevOpsProvider(ProjectManagementProvider)
    """

    # ----------------------------------------------------
    # Create Single Issue
    # ----------------------------------------------------

    @abstractmethod
    def create_issue(

        self,

        title,

        description,

        priority="medium",

        assignee=None,

        acceptance_criteria=None

    ):
        """
        Creates a single issue in the
        Project Management system.
        """
        pass

    # ----------------------------------------------------
    # Create Multiple Issues
    # ----------------------------------------------------

    @abstractmethod
    def create_multiple_issues(

        self,

        issues

    ):
        """
        Creates multiple issues.

        Used by PACE after meeting processing.
        """
        pass

    # ----------------------------------------------------
    # Get All Projects
    # ----------------------------------------------------

    @abstractmethod
    def get_projects(self):
        """
        Returns all available projects.
        """
        pass

    # ----------------------------------------------------
    # Get Specific Issue
    # ----------------------------------------------------

    @abstractmethod
    def get_issue(

        self,

        issue_id

    ):
        """
        Fetch details of an issue.
        """
        pass

    # ----------------------------------------------------
    # Update Existing Issue
    # ----------------------------------------------------

    @abstractmethod
    def update_issue(

        self,

        issue_id,

        data

    ):
        """
        Updates an issue.
        """
        pass

    # ----------------------------------------------------
    # Assign Issue
    # ----------------------------------------------------

    @abstractmethod
    def assign_issue(

        self,

        issue_id,

        assignee

    ):
        """
        Assign an issue to an employee.
        """
        pass

    # ----------------------------------------------------
    # Add Comment
    # ----------------------------------------------------

    @abstractmethod
    def add_comment(

        self,

        issue_id,

        comment

    ):
        """
        Adds a comment to an issue.
        """
        pass

    # ----------------------------------------------------
    # Close Issue
    # ----------------------------------------------------

    @abstractmethod
    def close_issue(

        self,

        issue_id

    ):
        """
        Marks issue as completed.
        """
        pass