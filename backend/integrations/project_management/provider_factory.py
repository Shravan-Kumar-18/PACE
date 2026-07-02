"""
==========================================================
File : provider_factory.py

Purpose:
Factory class responsible for selecting the
appropriate Project Management provider.

The rest of the PACE application should NEVER
directly create PlaneProvider or JiraProvider.

Instead, every module should call:

    get_pm_provider()

This makes switching between Plane, Jira,
Azure DevOps or any future platform as simple
as changing one environment variable.

Author : Shravan Kumar N
Project : PACE
==========================================================
"""

# --------------------------------------------------------
# Imports
# --------------------------------------------------------

import os

from dotenv import load_dotenv

from .plane_provider import PlaneProvider

# Future Providers
# from .jira_provider import JiraProvider
# from .azure_devops_provider import AzureDevOpsProvider


# --------------------------------------------------------
# Load Environment Variables
# --------------------------------------------------------

load_dotenv()


# --------------------------------------------------------
# Factory Function
# --------------------------------------------------------

def get_pm_provider():

    """
    Returns the configured Project Management Provider.

    Current Supported Providers
    ---------------------------

    plane

    Future Providers
    ----------------

    jira

    azure_devops

    clickup

    asana
    """
    from config.settings import PM_PROVIDER
    provider = PM_PROVIDER.lower()

    # --------------------------------------------
    # Plane
    # --------------------------------------------

    if provider == "plane":

        return PlaneProvider()

    # --------------------------------------------
    # Jira
    # --------------------------------------------

    # elif provider == "jira":
    #
    #     return JiraProvider()

    # --------------------------------------------
    # Azure DevOps
    # --------------------------------------------

    # elif provider == "azure_devops":
    #
    #     return AzureDevOpsProvider()

    # --------------------------------------------
    # Invalid Provider
    # --------------------------------------------

    raise ValueError(

        f"Unsupported Project Management Provider : {provider}"

    )