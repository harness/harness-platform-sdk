"""Checks API client for Harness SDK.

Provides CRUD operations for checks resources.
"""

from __future__ import annotations

from collections.abc import Iterator

import yaml

from harness_platform_sdk.client import HarnessClient
from harness_platform_sdk.models.idp_api.idp_checks import (
    IdpCheckCreateRequest,
    IdpCheckResponse,
)
from harness_platform_sdk.pagination import PaginationStyle
from harness_platform_sdk.scope import Scope


class IdpCheckApi:
    """API client for checks operations."""

    def __init__(self, client: HarnessClient) -> None:
        """Initialize ChecksApi with HarnessClient.

        Args:
            client: HarnessClient instance for making requests.
        """
        self._client = client

    @property
    def root_api_path(self) -> str:
        """Return the root API path for checks."""
        return "/gateway/v1/checks"

    @property
    def wrap_key(self) -> str:
        """Return the wrap key for the response."""
        return "check_details"

    @property
    def unwrap_key(self) -> str:
        """Return the unwrap key for the response."""
        return "check_details"

    @property
    def should_wrap(self) -> bool:
        """Return whether response should be wrapped."""
        return True

    @property
    def default_params(self):
        """Get the Default Request Parameters configuration."""
        return getattr(self, "_default_params", None)

    @default_params.setter
    def default_params(self, resolved: Scope) -> dict:
        """Resolve Scope Variables and Set Default Params.

        Args:
            resolved: Call-time scope (takes precedence).

        Returns:
            Dictionary of Parsed Querystrings from the scope

        Raises:
            ScopeNotSetError: If required fields are missing.
        """
        ### If a hierarchy aware resource, then use this to support
        ### optional pathing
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
        ####
        # self._default_params = self._client._build_url("&".join([
        #     "accountIdentifier={account_id}",
        #     "orgIdentifier={org}",
        #     "projectIdentifier={project}"
        # ]), resolved, is_params=True)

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

    def _wrapped_body(self, body: IdpCheckCreateRequest, is_yaml: bool | None = False) -> dict:
        """Resolve and wrap the body payload to additionally inject scope details into the payload."""
        body = body.model_dump(exclude_none=True)

        if "accountIdentifier" not in body or body["accountIdentifier"] is None:
            body["accountIdentifier"] = self.resolved_scope.account_id
        if "orgIdentifier" not in body or body["orgIdentifier"] is None:
            body["orgIdentifier"] = self.resolved_scope.org
        if "projectIdentifier" not in body or body["projectIdentifier"] is None:
            body["projectIdentifier"] = self.resolved_scope.project

        response = {self.wrap_key: body}

        if not self.should_wrap or self.wrap_key is None:
            return body

        if is_yaml:
            return yaml.dump(response)

        return response

    def _unwrapped_response(self, unwrapped_response: dict) -> IdpCheckResponse:
        """Resolve and wrap the body payload to additionally inject scope details into the payload."""
        response_obj = unwrapped_response
        if self.unwrap_key in unwrapped_response:
            response_obj = unwrapped_response[self.unwrap_key]
        if "check" in unwrapped_response:
            response_obj = unwrapped_response["check"]
        if "accountIdentifier" in unwrapped_response:
            response_obj["accountIdentifier"] = unwrapped_response["accountIdentifier"]
        if "orgIdentifier" in unwrapped_response:
            response_obj["orgIdentifier"] = unwrapped_response["orgIdentifier"]
        if "projectIdentifier" in unwrapped_response:
            response_obj["projectIdentifier"] = unwrapped_response["projectIdentifier"]
        return IdpCheckResponse(**response_obj)

    def list(self, scope: Scope | None = None, **kwargs) -> Iterator[IdpCheckResponse]:
        """List checkss in the specified organization.

        Args:
            scope: Scope containing org. If None, uses client default scope.
            **kwargs: Additional query parameters (e.g., searchTerm).

        Yields:
            IdpCheckResponse: Individual checks items across all pages.

        Raises:
            ScopeNotSetError: If scope cannot be resolved.
        """
        self.resolved_scope = scope
        kwargs.update(self.default_params)

        url = self._client._build_url(
            "{root_api_path}",
            self.resolved_scope,
            root_api_path=self.root_api_path,
        )
        outputs = self._client._paginate(
            url,
            params=kwargs,
            response_model=None,  # IdpCheckResponse,
            pagination_style=PaginationStyle.OFFSET,  # per pagination_inventory.md
            scope=self.resolved_scope,
        )

        return iter([self._unwrapped_response(elem) for elem in outputs])

    def get(
        self, identifier: str, custom_check: bool | None = True, scope: Scope | None = None
    ) -> IdpCheckResponse:
        """Get a single checks by ID.

        Args:
            identifier: Check identifier.
            custom_check: Whether to retrieve custom checks.
            scope: Scope containing resource scope. If None, uses client default scope.

        Returns:
            IdpCheckResponse: The requested checks.

        Raises:
            ScopeNotSetError: If scope cannot be resolved.
            ApiError: For non-2xx responses.
        """
        self.resolved_scope = scope
        url = self._client._build_url(
            "{root_api_path}/{identifier}",
            self.resolved_scope,
            root_api_path=self.root_api_path,
            identifier=identifier,
        )
        query_params = {"custom": custom_check} | self.default_params

        response = self._client._get(url, params=query_params, response_model=None)
        if not response:
            return {}

        unwrapped = self._client._unwrap_response(
            key_type="check_details", raw_data=response, scope=self.resolved_scope
        )
        return self._unwrapped_response(unwrapped)

    def create(self, body: IdpCheckCreateRequest, scope: Scope | None = None) -> IdpCheckResponse:
        """Create a new checks.

        Args:
            body: IdpCheckCreateRequest request with required fields.
            scope: Scope containing resource scope. If None, uses client default scope.
            scope: Scope containing org. If None, uses client default scope.

        Returns:
            IdpCheckResponse: The created checks.

        Raises:
            ScopeNotSetError: If scope cannot be resolved.
            ApiError: For non-2xx responses.
        """
        self.resolved_scope = scope
        url = self._client._build_url(
            "{root_api_path}",
            self.resolved_scope,
            root_api_path=self.root_api_path,
        )

        wrapped_body = self._wrapped_body(body=body)
        response = self._client._post(
            url, params=self.default_params, body=wrapped_body, response_model=None
        )
        # 2026-12-11
        # NOTE: Because the response for an UPDATE does not return any of the details about what was updated
        # we will need to merge the request payload with any `governanceMetadata` changes.... assuming that
        # it is a success
        response_payload = dict(IdpCheckResponse(**wrapped_body[self.wrap_key]))
        unwrapped = self._client._unwrap_response(key_type=self.unwrap_key, raw_data=response)
        response_payload.update(dict(unwrapped))
        return IdpCheckResponse(**response_payload)

    def update(
        self,
        identifier: str,
        body: IdpCheckCreateRequest,
        scope: Scope | None = None,
    ) -> IdpCheckResponse:
        """Update an existing checks.

        Args:
            identifier: checks identifier.
            body: IdpCheckCreateRequest request with updated fields.
            scope: Scope containing resource scope. If None, uses client default scope.

        Returns:
            IdpCheckResponse: The updated checks.

        Raises:
            ScopeNotSetError: If scope cannot be resolved.
            ApiError: For non-2xx responses.
        """
        self.resolved_scope = scope
        url = self._client._build_url(
            "{root_api_path}/{identifier}",
            self.resolved_scope,
            root_api_path=self.root_api_path,
            identifier=identifier,
        )

        wrapped_body = self._wrapped_body(body=body)
        response = self._client._put(
            url, params=self.default_params, body=wrapped_body, response_model=None
        )
        # 2026-12-11
        # NOTE: Because the response for an UPDATE does not return any of the details about what was updated
        # we will need to merge the request payload with any `governanceMetadata` changes.... assuming that
        # it is a success
        response_payload = dict(IdpCheckResponse(**wrapped_body[self.wrap_key]))
        unwrapped = self._client._unwrap_response(key_type=self.unwrap_key, raw_data=response)
        response_payload.update(dict(unwrapped))
        return IdpCheckResponse(**response_payload)

    def delete(
        self, identifier: str, force_delete: bool | None = False, scope: Scope | None = None
    ) -> dict | None:
        """Delete a checks.

        Args:
            identifier: checks identifier.
            force_delete: Whether to force delete the checks.
            scope: Scope containing resource scope. If None, uses client default scope.

        Returns:
            dict | None: Response data (typically empty for DELETE).

        Raises:
            ScopeNotSetError: If scope cannot be resolved.
            ApiError: For non-2xx responses.
        """
        self.resolved_scope = scope
        url = self._client._build_url(
            "{root_api_path}/{identifier}",
            self.resolved_scope,
            root_api_path=self.root_api_path,
            identifier=identifier,
        )
        query_params = {"force_delete": force_delete} | self.default_params
        return self._client._delete(url, params=query_params, response_model=None)
