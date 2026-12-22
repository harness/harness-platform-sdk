"""ApiKeys API client for Harness SDK.

Provides CRUD operations for apikeys resources.
"""

from __future__ import annotations

from collections.abc import Iterator

import yaml

from harness_platform_sdk.client import HarnessClient, HarnessConfigException
from harness_platform_sdk.models.ng_api.api_keys import (
    ApiKeyCreateRequest,
    ApiKeyResponse,
)
from harness_platform_sdk.pagination import PaginationStyle
from harness_platform_sdk.scope import Scope


class ApiKeysApi:
    """API client for apikeys operations."""

    def __init__(self, client: HarnessClient) -> None:
        """Initialize ApiKeysApi with HarnessClient.

        Args:
            client: HarnessClient instance for making requests.
        """
        self._client = client

    @property
    def root_api_path(self) -> str:
        """Return the base API path for this resource."""
        return "/ng/api/apikey"

    @property
    def wrap_key(self) -> str:
        """Return the key used to wrap request bodies."""
        return ""

    @property
    def unwrap_key(self) -> str:
        """Return the key used to unwrap response bodies."""
        return "apiKey"

    @property
    def should_wrap(self) -> bool:
        """Return whether request bodies should be wrapped."""
        return False

    @property
    def valid_types(self) -> dict:
        """Return the mapping of accepted key types to API values."""
        return {
            "user": "USER",
            "service_account": "SERVICE_ACCOUNT",
            "ssh_key": "SSH_KEY",
            "pgp_key": "PGP_KEY",
            "scoped_token": "SCOPED_TOKEN",
        }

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

    def _query_payload(self, parent_identifier: str, api_key_type: str) -> dict:

        payload = self.default_params
        payload["parentIdentifier"] = [parent_identifier]
        if api_key_type.lower() not in self.valid_types.keys():
            valid = ", ".join(self.valid_types.keys())
            raise HarnessConfigException(
                f"Invalid 'api_key_type' {api_key_type} provided. Valid values are {valid}"
            )
        payload["apiKeyType"] = [self.valid_types[api_key_type.lower()]]

        return payload

    def _wrapped_body(self, body: ApiKeyCreateRequest, is_yaml: bool | None = False) -> dict:
        """Resolve and wrap the body payload to additionally inject scope details into the payload."""
        body = body.model_dump(by_alias=True, exclude_none=True)

        if "accountIdentifier" not in body or body["accountIdentifier"] is None:
            body["accountIdentifier"] = self.resolved_scope.account_id
        if "orgIdentifier" not in body or body["orgIdentifier"] is None:
            body["orgIdentifier"] = self.resolved_scope.org
        if "projectIdentifier" not in body or body["projectIdentifier"] is None:
            body["projectIdentifier"] = self.resolved_scope.project

        api_key_type = body["apiKeyType"]
        if api_key_type.lower() not in self.valid_types.keys():
            valid = ", ".join(self.valid_types.keys())
            raise HarnessConfigException(
                f"Invalid 'api_key_type' {api_key_type} provided. Valid values are {valid}"
            )
        body["apiKeyType"] = self.valid_types[api_key_type.lower()]

        response = {self.wrap_key: body}

        if not self.should_wrap or self.wrap_key is None:
            return body

        if is_yaml:
            return yaml.dump(response)

        return response

    def _unwrapped_response(self, unwrapped_response: dict) -> ApiKeyResponse:
        """Resolve and wrap the body payload to additionally inject scope details into the payload."""
        # 2026-04-20
        # NOTE: This is a workaround because the payload doesn't return a completely standardized
        # response. Therefore, we need to construct one.
        response_obj = unwrapped_response
        if "data" in unwrapped_response:
            response_obj = unwrapped_response["data"]
        if self.unwrap_key in response_obj:
            for key, value in response_obj[self.unwrap_key].items():
                response_obj[key] = value
            del response_obj[self.unwrap_key]
        return ApiKeyResponse(**response_obj)

    def list(
        self, parent_identifier: str, api_key_type: str, scope: Scope | None = None, **kwargs
    ) -> Iterator[ApiKeyResponse]:
        """List apikeyss in the specified organization.

        Args:
            parent_identifier: Must be an existing USER_ACCOUNT or SERVICE_ACCOUNT identifier
            api_key_type: Must be one of 'USER, SERVICE_ACCOUNT, SSH_KEY, PGP_KEY, SCOPED_TOKEN'
            scope: Scope containing org. If None, uses client default scope.
            **kwargs: Additional query parameters (e.g., searchTerm).

        Yields:
            ApiKeyResponse: Individual apikeys items across all pages.

        Raises:
            ScopeNotSetError: If scope cannot be resolved.
        """
        self.resolved_scope = scope
        kwargs.update(
            self._query_payload(parent_identifier=parent_identifier, api_key_type=api_key_type)
        )

        url = self._client._build_url(
            "{root_api_path}",
            self.resolved_scope,
            root_api_path=self.root_api_path,
        )
        return self._client._paginate(
            url,
            params=kwargs,
            response_model=ApiKeyResponse,
            pagination_style=PaginationStyle.OFFSET,  # per pagination_inventory.md
            scope=self.resolved_scope,
            unwrap_field=self.unwrap_key,  # API wraps each item in a "self.unwrap_key" field
        )

    def get(
        self, parent_identifier: str, api_key_type: str, identifier: str, scope: Scope | None = None
    ) -> ApiKeyResponse:
        """Get a single apikeys by ID.

        Args:
            parent_identifier: Identifier of the parent (user or service account) owning the key.
            api_key_type: Key type (user, service_account, ssh_key, pgp_key, scoped_token).
            identifier: Apikey identifier.
            scope: Scope containing resource scope. If None, uses client default scope.

        Returns:
            ApiKeyResponse: The requested apikeys.

        Raises:
            ScopeNotSetError: If scope cannot be resolved.
            ApiError: For non-2xx responses.
        """
        self.resolved_scope = scope
        default_params = self._query_payload(
            parent_identifier=parent_identifier, api_key_type=api_key_type
        )
        url = self._client._build_url(
            "{root_api_path}/aggregate/{identifier}",
            self.resolved_scope,
            root_api_path=self.root_api_path,
            identifier=identifier,
        )

        response = self._client._get(url, params=default_params, response_model=None)
        if not response:
            return {}

        return self._unwrapped_response(response)

    def create(self, body: ApiKeyCreateRequest, scope: Scope | None = None) -> ApiKeyResponse:
        """Create a new apikeys.

        Args:
            body: ApiKeyCreateRequest request with required fields.
            scope: Scope containing resource scope. If None, uses client default scope.
            scope: Scope containing org. If None, uses client default scope.

        Returns:
            ApiKeyResponse: The created apikeys.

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

        response = self._client._post(
            url, params=self.default_params, body=self._wrapped_body(body), response_model=None
        )

        return self._unwrapped_response(response)

    def update(
        self,
        identifier: str,
        body: ApiKeyCreateRequest,
        scope: Scope | None = None,
    ) -> ApiKeyResponse:
        """Update an existing apikeys.

        Args:
            identifier: apikeys identifier.
            body: ApiKeyCreateRequest request with updated fields.
            scope: Scope containing resource scope. If None, uses client default scope.

        Returns:
            ApiKeyResponse: The updated apikeys.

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

        response = self._client._put(
            url, params=self.default_params, body=self._wrapped_body(body), response_model=None
        )

        return self._unwrapped_response(response)

    def delete(
        self, parent_identifier: str, api_key_type: str, identifier: str, scope: Scope | None = None
    ) -> dict | None:
        """Delete a apikeys.

        Args:
            parent_identifier: Identifier of the parent (user or service account) owning the key.
            api_key_type: Key type (user, service_account, ssh_key, pgp_key, scoped_token).
            identifier: apikeys identifier.
            scope: Scope containing resource scope. If None, uses client default scope.

        Returns:
            dict | None: Response data (typically empty for DELETE).

        Raises:
            ScopeNotSetError: If scope cannot be resolved.
            ApiError: For non-2xx responses.
        """
        self.resolved_scope = scope
        default_params = self._query_payload(
            parent_identifier=parent_identifier, api_key_type=api_key_type
        )
        url = self._client._build_url(
            "{root_api_path}/{identifier}",
            self.resolved_scope,
            root_api_path=self.root_api_path,
            identifier=identifier,
        )
        return self._client._delete(url, params=default_params, response_model=None)
