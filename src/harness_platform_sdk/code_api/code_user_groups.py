"""CodeUserGroups API client for Harness SDK.

Provides CRUD operations for codeusergroups resources.
"""

from __future__ import annotations

from collections.abc import Iterator

import yaml

from harness_platform_sdk.client import HarnessClient
from harness_platform_sdk.models.code_api.code_user_groups import (
    CodeUserGroupCreateRequest,
    CodeUserGroupResponse,
)
from harness_platform_sdk.pagination import PaginationStyle
from harness_platform_sdk.scope import Scope


class CodeUserGroupApi:
    """API client for codeusergroups operations."""

    def __init__(self, client: HarnessClient) -> None:
        """Initialize CodeUserGroupsApi with HarnessClient.

        Args:
            client: HarnessClient instance for making requests.
        """
        self._client = client

    @property
    def root_api_path(self) -> str:
        """Root API path for code user groups."""
        return "/code/api/v1/usergroups"

    @property
    def wrap_key(self) -> str:
        """Wrap key for request bodies."""
        return ""

    @property
    def unwrap_key(self) -> str:
        """Unwrap key for response data."""
        return ""

    @property
    def should_wrap(self) -> bool:
        """Whether to wrap request bodies."""
        return False

    @property
    def default_params(self):
        """Get the Default Request Parameters configuration."""
        return getattr(self, "_default_params", None)

    @default_params.setter
    def default_params(self, resolved: Scope) -> None:  # type: ignore[override]
        """Resolve Scope Variables and Set Default Params.

        Args:
            resolved: Resolved scope with account, org, and project identifiers.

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
    def resolved_scope(self, scope: Scope) -> None:  # type: ignore[override]
        """Resolve Scope Variables and Set Default Params.

        Args:
            scope: Call-time scope (takes precedence).

        Returns:
            Resolved Scope with all required fields.

        Raises:
            ScopeNotSetError: If required fields are missing.
        """
        self._resolved_scope = self._client._resolve_scope(scope)  # type: ignore[assignment]
        # Call out to configure the default params
        self.default_params = self._resolved_scope

    def _wrapped_body(
        self, body: CodeUserGroupCreateRequest, is_yaml: bool | None = False
    ) -> dict | str:
        """Resolve and wrap the body payload to additionally inject scope details into the payload."""
        body_dict = body.model_dump(exclude_none=True)

        if "accountIdentifier" not in body_dict or body_dict["accountIdentifier"] is None:
            body_dict["accountIdentifier"] = self.resolved_scope.account_id
        if "orgIdentifier" not in body_dict or body_dict["orgIdentifier"] is None:
            body_dict["orgIdentifier"] = self.resolved_scope.org
        if "projectIdentifier" not in body_dict or body_dict["projectIdentifier"] is None:
            body_dict["projectIdentifier"] = self.resolved_scope.project

        response = {self.wrap_key: body_dict}

        if not self.should_wrap or self.wrap_key is None:
            return body_dict

        if is_yaml:
            return yaml.dump(response)

        return response

    def _unwrapped_response(self, unwrapped_response: dict) -> CodeUserGroupResponse:
        """Resolve and wrap the body payload to additionally inject scope details into the payload."""
        # 2026-04-20
        # NOTE: This is a workaround because the payload doesn't return a completely standardized
        # response. Therefore, we need to construct one.
        response_obj = unwrapped_response
        return CodeUserGroupResponse(**response_obj)

    def list(self, scope: Scope | None = None, **kwargs) -> Iterator[CodeUserGroupResponse]:
        """List codeusergroupss in the specified organization.

        Args:
            scope: Scope containing org. If None, uses client default scope.
            **kwargs: Additional query parameters (e.g., searchTerm).

        Yields:
            CodeUserGroupResponse: Individual codeusergroups items across all pages.

        Raises:
            ScopeNotSetError: If scope cannot be resolved.
        """
        self.resolved_scope = scope  # type: ignore[assignment]
        kwargs.update(self.default_params)

        url = self._client._build_url(
            "{root_api_path}",
            self.resolved_scope,
            root_api_path=self.root_api_path,
        )
        return self._client._paginate(
            url,  # type: ignore[arg-type]
            params=kwargs,
            response_model=CodeUserGroupResponse,
            pagination_style=PaginationStyle.OFFSET,  # per pagination_inventory.md
            scope=self.resolved_scope,
            unwrap_field=self.unwrap_key,  # API wraps each item in a "self.unwrap_key" field
        )

    def get(self, identifier: str, scope: Scope | None = None) -> CodeUserGroupResponse:
        """Get a single codeusergroups by ID.

        Args:
            identifier: CodeUserGroup identifier.
            scope: Scope containing resource scope. If None, uses client default scope.

        Returns:
            CodeUserGroupResponse: The requested codeusergroups.

        Raises:
            ScopeNotSetError: If scope cannot be resolved.
            ApiError: For non-2xx responses.
        """
        for list_group in self.list(scope=scope):
            if list_group.identifier == identifier:
                return list_group

        return {}
