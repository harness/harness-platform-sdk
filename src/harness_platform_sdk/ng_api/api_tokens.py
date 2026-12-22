"""ApiTokens API client for Harness SDK.

Provides CRUD operations for api_tokens resources.
"""

from __future__ import annotations

import time
from collections.abc import Iterator

import yaml

from harness_platform_sdk.client import HarnessClient, HarnessConfigException, HarnessSdkError
from harness_platform_sdk.models.ng_api.api_tokens import (
    ApiTokenCreatePgpRequest,
    ApiTokenCreateServiceAccountRequest,
    ApiTokenCreateSshRequest,
    ApiTokenCreateUserRequest,
    ApiTokenResponse,
)
from harness_platform_sdk.pagination import PaginationStyle
from harness_platform_sdk.scope import Scope


class ApiTokensApi:
    """API client for api_tokens operations."""

    def __init__(self, client: HarnessClient) -> None:
        """Initialize ApiTokensApi with HarnessClient.

        Args:
            client: HarnessClient instance for making requests.
        """
        self._client = client

    @property
    def root_api_path(self) -> str:
        """Return the base API path for this resource."""
        return "/ng/api/token"

    @property
    def wrap_key(self) -> str:
        """Return the key used to wrap request bodies."""
        return ""

    @property
    def unwrap_key(self) -> str:
        """Return the key used to unwrap response bodies."""
        return "token"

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

    def _query_payload(
        self, parent_identifier: str, api_key_identifier: str, api_key_type: str
    ) -> dict:

        payload = self.default_params
        payload["parentIdentifier"] = [parent_identifier]
        payload["apiKeyIdentifier"] = [api_key_identifier]
        if api_key_type.lower() not in self.valid_types.keys():
            valid = ", ".join(self.valid_types.keys())
            raise HarnessConfigException(
                f"Invalid 'api_key_type' {api_key_type} provided. Valid values are {valid}"
            )
        payload["apiKeyType"] = [self.valid_types[api_key_type.lower()]]

        return payload

    def _wrapped_body(self, body: ApiTokenCreateRequest, is_yaml: bool | None = False) -> dict:
        """Resolve and wrap the body payload to additionally inject scope details into the payload."""
        # by_alias=True emits the camelCase API keys (e.g. parentIdentifier) for
        # every field, including nested models.
        body = body.model_dump(by_alias=True, exclude_none=True)

        if "accountIdentifier" not in body or body["accountIdentifier"] is None:
            body["accountIdentifier"] = self.resolved_scope.account_id
        if "orgIdentifier" not in body or body["orgIdentifier"] is None:
            if self.resolved_scope.org is not None:
                body["orgIdentifier"] = self.resolved_scope.org
        if "projectIdentifier" not in body or body["projectIdentifier"] is None:
            if self.resolved_scope.project is not None:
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

    def _unwrapped_response(self, unwrapped_response: dict) -> ApiTokenResponse:
        """Resolve and wrap the body payload to additionally inject scope details into the payload."""
        # 2026-04-20
        # NOTE: This is a workaround because the payload doesn't return a completely standardized
        # response. Therefore, we need to construct one.
        response_obj = unwrapped_response
        if "data" in unwrapped_response:
            response_obj = unwrapped_response["data"]
        return ApiTokenResponse(**response_obj)

    def list(
        self,
        parent_identifier: str,
        api_key_identifier: str,
        api_key_type: str,
        scope: Scope | None = None,
        **kwargs,
    ) -> Iterator[ApiTokenResponse]:
        """List api_tokenss in the specified organization.

        Args:
            parent_identifier: Identifier of the parent (user or service account) owning the key.
            api_key_identifier: Identifier of the API key that owns the token.
            api_key_type: Key type (user, service_account, ssh_key, pgp_key, scoped_token).
            scope: Scope containing org. If None, uses client default scope.
            **kwargs: Additional query parameters (e.g., searchTerm).

        Yields:
            ApiTokenResponse: Individual api_tokens items across all pages.

        Raises:
            ScopeNotSetError: If scope cannot be resolved.
        """
        self.resolved_scope = scope
        kwargs.update(
            self._query_payload(
                parent_identifier=parent_identifier,
                api_key_identifier=api_key_identifier,
                api_key_type=api_key_type,
            )
        )

        url = self._client._build_url(
            "{root_api_path}/aggregate",
            self.resolved_scope,
            root_api_path=self.root_api_path,
        )
        return self._client._paginate(
            url,
            params=kwargs,
            response_model=ApiTokenResponse,
            pagination_style=PaginationStyle.OFFSET,  # per pagination_inventory.md
            scope=self.resolved_scope,
            unwrap_field=self.unwrap_key,  # API wraps each item in a "self.unwrap_key" field
        )

    def get(
        self,
        identifier: str,
        parent_identifier: str,
        api_key_identifier: str,
        api_key_type: str,
        scope: Scope | None = None,
    ) -> ApiTokenResponse:
        """Get a single api_tokens by ID.

        Args:
            parent_identifier: Identifier of the parent (user or service account) owning the key.
            api_key_identifier: Identifier of the API key that owns the token.
            api_key_type: Key type (user, service_account, ssh_key, pgp_key, scoped_token).
            identifier: Apitoken identifier.
            scope: Scope containing resource scope. If None, uses client default scope.

        Returns:
            ApiTokenResponse: The requested api_tokens.

        Raises:
            ScopeNotSetError: If scope cannot be resolved.
            ApiError: For non-2xx responses.
        """
        all_tokens = self.list(
            parent_identifier=parent_identifier,
            api_key_identifier=api_key_identifier,
            api_key_type=api_key_type,
            scope=scope,
        )
        for returned_token in all_tokens:
            if returned_token.identifier == identifier:
                return returned_token
        return {}

    def create(self, body: ApiTokenCreateRequest, scope: Scope | None = None) -> ApiTokenResponse:
        """Create a new api_tokens.

        Args:
            body: ApiTokenCreateRequest request with required fields.
            scope: Scope containing resource scope. If None, uses client default scope.
            scope: Scope containing org. If None, uses client default scope.

        Returns:
            ApiTokenResponse: The created api_tokens.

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

        if "status" in response and response["status"] == "SUCCESS":
            counter = 0
            while counter < 3:
                output = self.get(
                    identifier=body.identifier,
                    parent_identifier=body.parent_identifier,
                    api_key_identifier=body.api_key_identifier,
                    api_key_type=body.api_key_type,
                    scope=scope,
                )
                if output:
                    if "data" in response:
                        output.token = response["data"]
                    return output
                counter += 1
                time.sleep(10)
            raise HarnessSdkError(f"Failure in getting details from creation of {body.identifier}")
        raise HarnessSdkError(f"Failure in getting details from creation of {response}")

    def update(
        self,
        identifier: str,
        body: ApiTokenCreateRequest,
        scope: Scope | None = None,
    ) -> ApiTokenResponse:
        """Update an existing api_tokens.

        Args:
            identifier: api_tokens identifier.
            body: ApiTokenCreateRequest request with updated fields.
            scope: Scope containing resource scope. If None, uses client default scope.

        Returns:
            ApiTokenResponse: The updated api_tokens.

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
        self,
        identifier: str,
        parent_identifier: str,
        api_key_identifier: str,
        api_key_type: str,
        scope: Scope | None = None,
    ) -> dict | None:
        """Delete a api_tokens.

        Args:
            parent_identifier: Identifier of the parent (user or service account) owning the key.
            api_key_identifier: Identifier of the API key that owns the token.
            api_key_type: Key type (user, service_account, ssh_key, pgp_key, scoped_token).
            identifier: api_tokens identifier.
            scope: Scope containing resource scope. If None, uses client default scope.

        Returns:
            dict | None: Response data (typically empty for DELETE).

        Raises:
            ScopeNotSetError: If scope cannot be resolved.
            ApiError: For non-2xx responses.
        """
        self.resolved_scope = scope
        default_params = self._query_payload(
            parent_identifier=parent_identifier,
            api_key_identifier=api_key_identifier,
            api_key_type=api_key_type,
        )
        url = self._client._build_url(
            "{root_api_path}/{identifier}",
            self.resolved_scope,
            root_api_path=self.root_api_path,
            identifier=identifier,
        )
        return self._client._delete(url, params=default_params, response_model=None)
