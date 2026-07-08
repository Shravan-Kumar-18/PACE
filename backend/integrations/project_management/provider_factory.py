"""
==========================================================
File : provider_factory.py

Purpose:
Enterprise Provider Factory.

Responsible for creating the configured
Project Management provider.

PACE never directly creates PlaneProvider,
JiraProvider or AzureProvider.

Author : Shravan Kumar N
Project : PACE
==========================================================
"""

# --------------------------------------------------------
# Imports
# --------------------------------------------------------

from config.settings import PM_PROVIDER

from integrations.project_management.plane_provider import (
    PlaneProvider
)

# Future Providers
'''from integrations.project_management.jira_provider import (
    JiraProvider
)'''

'''from integrations.project_management.azure_provider import (
    AzureProvider
)'''

'''from integrations.project_management.github_provider import (
    GithubProvider
)'''


# --------------------------------------------------------
# Provider Factory
# --------------------------------------------------------

class ProviderFactory:

    """
    Factory responsible for creating
    Project Management providers.
    """

    _providers = {

        "plane": PlaneProvider,

        #"jira": JiraProvider,

        #"azure": AzureProvider,

        #"github": GithubProvider

    }

    # --------------------------------------------------

    @classmethod
    def register_provider(

        cls,

        name,

        provider_class

    ):

        """
        Register a new provider at runtime.
        """

        cls._providers[name.lower()] = provider_class

    # --------------------------------------------------

    @classmethod
    def get_provider(

        cls,

        provider_name=None

    ):

        """
        Returns the requested provider.

        If provider_name is None,
        the provider configured in
        settings.py is returned.
        """

        if provider_name is None:

            provider_name = PM_PROVIDER

        provider_name = provider_name.lower()

        if provider_name not in cls._providers:

            supported = ", ".join(

                cls._providers.keys()

            )

            raise ValueError(

                f"Unsupported Provider '{provider_name}'. "

                f"Supported Providers: {supported}"

            )

        return cls._providers[provider_name]()


# --------------------------------------------------------
# Backward Compatibility
# --------------------------------------------------------

def get_pm_provider():

    """
    Legacy wrapper.

    Existing code using
    get_pm_provider()
    continues to work.
    """

    return ProviderFactory.get_provider()