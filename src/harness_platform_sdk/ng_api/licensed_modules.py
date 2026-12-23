"""LicensedModules API client for Harness SDK.

Provides CRUD operations for LicensedModules resources.
"""

from __future__ import annotations

from collections.abc import Iterator

import yaml

from harness_platform_sdk.client import HarnessClient, HarnessConfigException
from harness_platform_sdk.models.ng_api.licensed_modules import (
    LicensedModulesResponse,
)
from harness_platform_sdk.pagination import PaginationStyle
from harness_platform_sdk.scope import Scope


class LicensedModulesApi:
    """API client for LicensedModules operations."""

    def __init__(self, client: HarnessClient) -> None:
        """Initialize LicensedModulesApi with HarnessClient.

        Args:
            client: HarnessClient instance for making requests.
        """
        self._client = client

    @property
    def root_api_path(self) -> str:
        """Get the root API path for infrastructure endpoints.

        Returns:
            str: The base API path for infrastructure operations.
        """
        return "/v1/licensedModules"

    @property
    def wrap_key(self) -> str:
        """Get the wrap key for infrastructure request bodies.

        Returns:
            str: The key used to wrap infrastructure data in API requests.
        """
        return ""

    @property
    def unwrap_key(self) -> str:
        """Get the response unwrap key for infrastructure data.

        Returns:
            str: The key used to extract infrastructure data from API responses.
        """
        return ""

    @property
    def should_wrap(self) -> bool:
        """Check if request bodies should be wrapped.

        Returns:
            bool: True if request bodies need to be wrapped before sending to API.
        """
        return False

    @property
    def default_params(self):
        """Get the Default Request Parameters configuration."""
        return getattr(self, "_default_params", None)

    @default_params.setter
    def default_params(self, resolved: Scope) -> dict:
        """Resolve Scope Variables and Set Default Params.

        Args:
            resolved: Resolved scope used to build the default query parameters.

        Returns:
            Dictionary of Parsed Querystrings from the scope

        Raises:
            ScopeNotSetError: If required fields are missing.
        """
        path_template = ["accountIdentifier={account_id}"]
        if resolved.org is not None:
            path_template.append("orgIdentifier={org}")
        if resolved.project is not None:
            path_template.append("projectIdentifier={project}")
        self._default_params = self._client._build_url(
            "&".join(path_template),
            resolved,
            is_params=True,
        )

    @property
    def resolved_scope(self):
        """Get the Resolved Scope configuration."""
        return getattr(self, "_resolved_scope", None)

    @resolved_scope.setter
    def resolved_scope(self, scope: Scope) -> str:
        """Resolve Scope Variables and Set Default Params.

        Args:
            scope: Call-time scope (takes precedence).

        Returns:
            Resolved Scope with all required fields.

        Raises:
            ScopeNotSetError: If required fields are missing.
        """
        self._resolved_scope = self._client._resolve_scope(scope)
        # Call out to configure the default params
        self.default_params = self._resolved_scope

    def list(self, scope: Scope | None = None) -> Iterator[str]:
        """List LicensedModules in the specified organization.

        Args:
            scope: Scope containing org. If None, uses client default scope.

        Yields:
            LicensedModulesResponse: Individual LicensedModules items across all pages.

        Raises:
            ScopeNotSetError: If scope cannot be resolved.
        """
        self.resolved_scope = scope

        url = self._client._build_url(
            "{root_api_path}",
            self.resolved_scope,
            root_api_path=self.root_api_path,
        )
        response = self._client._get(url, params=self.default_params, response_model=None)

        if not response:
            return []

        if "licensedModules" not in response:
            raise HarnessConfigException(f"Invalid Response when looking up licensed modules")

        return response["licensedModules"]

    def is_licensed(self, identifier: str, scope: Scope | None = None) -> bool:
        """Check if module is licensed.

        Args:
            identifier: LicensedModule identifier.
            scope: Scope containing resource scope. If None, uses client default scope.

        Returns:
            LicensedModulesResponse: The requested LicensedModules.

        Raises:
            ScopeNotSetError: If scope cannot be resolved.
            ApiError: For non-2xx responses.
        """
        for licenses in self.list(scope=scope):
            if licenses == identifier:
                return True
        return False
