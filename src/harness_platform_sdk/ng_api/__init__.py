"""Next Generation API resources.

Provides APIs for managing organizations, projects, connectors, secrets,
services, user groups, and other resources under the /ng/ path root.
"""

from .api_keys import ApiKeysApi
from .api_tokens import ApiTokensApi
from .connectors import ConnectorsApi
from .environments_v2 import EnvironmentsV2Api
from .infrastructures import InfrastructuresApi
from .licensed_modules import LicensedModulesApi
from .organizations import OrganizationsApi
from .projects import ProjectsApi
from .secrets import SecretsApi
from .service_accounts import ServiceAccountsApi
from .service_overrides import ServiceOverridesApi
from .services import ServicesApi
from .user_groups import UserGroupsApi
from .variables import VariablesApi

__all__ = [
    "ApiKeysApi",
    "ApiTokensApi",
    "OrganizationsApi",
    "ProjectsApi",
    "ServicesApi",
    "ConnectorsApi",
    "SecretsApi",
    "EnvironmentsV2Api",
    "InfrastructuresApi",
    "UserGroupsApi",
    "VariablesApi",
    "ServiceOverridesApi",
    "ServiceAccountsApi",
    "LicensedModulesApi",
]
