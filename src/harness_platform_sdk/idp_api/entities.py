"""Entities API client for Harness SDK.

Provides CRUD operations for entity resources.
"""

from __future__ import annotations

from collections.abc import Iterator

import yaml

from harness_platform_sdk.client import HarnessClient
from harness_platform_sdk.models.idp_api.entities import (
    EntityComponentCreateRequest,
    EntityCreateRequest,
    EntityResourceCreateRequest,
    EntityResponse,
    EntitySystemCreateRequest,
    EntityWorkflowCreateRequest,
)
from harness_platform_sdk.pagination import PaginationStyle
from harness_platform_sdk.scope import Scope


class EntityApi:
    """API client for entity operations."""

    def __init__(self, client: HarnessClient) -> None:
        """Initialize EntityApi with HarnessClient.

        Args:
            client: HarnessClient instance for making requests.
        """
        self._client = client

    @property
    def root_api_path(self) -> str:
        """Get the root API path for entity endpoints.

        Returns:
            str: The base API path for entity operations.
        """
        return "/v1/entities"

    @property
    def wrap_key(self) -> str:
        """Get the wrap key for entity request bodies.

        Returns:
            str: The key used to wrap entity data in API requests, or None if not used.
        """
        return None

    @property
    def unwrap_key(self) -> str:
        """Get the response unwrap key for entity data.

        Returns:
            str: The key used to extract entity data from API responses, or None if not needed.
        """
        return None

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
    def default_params(self, resolved: Scope) -> None:
        """Resolve scope into query string parameters and cache them.

        Args:
            resolved: Scope containing account/org/project context.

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
    def resolved_scope(self, scope: Scope) -> None:
        """Resolve and cache the scope, then derive default query parameters and IDP hierarchy.

        Args:
            scope: Call-time scope (takes precedence over client defaults).

        Raises:
            ScopeNotSetError: If required fields are missing.
        """
        self._resolved_scope = self._client._resolve_scope(scope)
        # Automatically configure query parameters from resolved scope
        self.default_params = self._resolved_scope
        # Resolve the IDP scope hierarchy (account:org:project)
        self.idp_scope = self._client._resolve_idp_hierarchy(self.resolved_scope)

    def _wrapped_body(self, body: EntityCreateRequest, is_yaml: bool | None = False) -> dict:
        """Prepare entity request body in YAML format with scope identifiers and API version.

        Converts pydantic model to dict, loads embedded YAML if present, fills in scope identifiers,
        and returns the entire entity as YAML string (required format by API).
        """
        # Convert pydantic model to dict
        if isinstance(body, EntityCreateRequest):
            body = body.model_dump(exclude_none=True)

        # Parse YAML if embedded in body
        if "yaml" in body:
            body = yaml.safe_load(body["yaml"])

        # Fill in scope identifiers if not provided in request
        if "accountIdentifier" not in body or body["accountIdentifier"] is None:
            body["accountIdentifier"] = self.resolved_scope.account_id
        if "orgIdentifier" not in body or body["orgIdentifier"] is None:
            body["orgIdentifier"] = self.resolved_scope.org
        if "projectIdentifier" not in body or body["projectIdentifier"] is None:
            body["projectIdentifier"] = self.resolved_scope.project

        # Add required Kubernetes-style metadata if missing
        if "apiVersion" not in body:
            body["apiVersion"] = "harness.io/v1"

        if "metadata" not in body:
            body["metadata"] = {"description": body.get("description", "")}

        if "spec" not in body:
            body["spec"] = {"lifecycle": body.get("lifecycle", "")}

        # Remove description from top level (now in metadata)
        if "description" in body:
            del body["description"]

        # API requires entity as YAML string
        response = {"yaml": yaml.dump(body)}
        return response

    def _unwrapped_response(self, unwrapped_response: dict) -> EntityResponse:
        """Convert API response to EntityResponse model."""
        response_obj = unwrapped_response
        return EntityResponse(**response_obj)

    def list(
        self, scope: Scope | None = None, recursive=False, **kwargs
    ) -> Iterator[EntityResponse]:
        """List entities in the specified organization.

        Args:
            scope: Scope containing org. If None, uses client default scope.
            recursive: If True, recursively list entities.
            **kwargs: Additional query parameters (e.g., searchTerm).

        Yields:
            EntityResponse: Individual entity items across all pages.

        Raises:
            ScopeNotSetError: If scope cannot be resolved.
        """
        self.resolved_scope = scope
        kwargs.update(self.default_params)
        kwargs["scopes"] = self.idp_scope

        url = self._client._build_url(
            "{root_api_path}",
            self.resolved_scope,
            root_api_path=self.root_api_path,
        )
        return self._client._paginate(
            url,
            params=kwargs,
            response_model=EntityResponse,
            pagination_style=PaginationStyle.OFFSET,  # per pagination_inventory.md
            # scope=self.resolved_scope,
            unwrap_field=self.unwrap_key,  # API wraps each item in a "self.unwrap_key" field
        )

    def get(self, identifier: str, kind: str, scope: Scope | None = None) -> EntityResponse:
        """Get a single entity by ID and kind.

        Args:
            identifier: Entity identifier.
            kind: Entity kind.
            scope: Scope containing resource scope. If None, uses client default scope.

        Returns:
            EntityResponse: The requested entity.

        Raises:
            ScopeNotSetError: If scope cannot be resolved.
            ApiError: For non-2xx responses.
        """
        self.resolved_scope = scope
        url = self._client._build_url(
            "{root_api_path}/{idp_scope}/{kind}/{identifier}",
            self.resolved_scope,
            root_api_path=self.root_api_path,
            identifier=identifier,
            kind=kind,
            idp_scope=self.idp_scope,
        )

        response = self._client._get(url, params=self.default_params, response_model=None)
        if not response:
            return {}

        unwrapped = self._client._unwrap_response(
            key_type=self.unwrap_key, raw_data=response, scope=self.resolved_scope
        )
        return EntityResponse(**unwrapped)

    def create(self, body: EntityCreateRequest, scope: Scope | None = None) -> EntityResponse:
        """Create a new entity.

        Args:
            body: EntityCreateRequest with required fields.
            scope: Scope containing resource scope. If None, uses client default scope.

        Returns:
            EntityResponse: The created entity.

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

        unwrapped = self._client._unwrap_response(key_type=self.unwrap_key, raw_data=response)
        return EntityResponse(**unwrapped)

    def update(
        self,
        identifier: str,
        kind: str,
        body: EntityCreateRequest,
        scope: Scope | None = None,
    ) -> EntityResponse:
        """Update an existing entity.

        Args:
            identifier: Entity identifier.
            kind: Entity kind.
            body: EntityCreateRequest with updated fields.
            scope: Scope containing resource scope. If None, uses client default scope.

        Returns:
            EntityResponse: The updated entity.

        Raises:
            ScopeNotSetError: If scope cannot be resolved.
            ApiError: For non-2xx responses.
        """
        self.resolved_scope = scope
        url = self._client._build_url(
            "{root_api_path}/{idp_scope}/{kind}/{identifier}",
            self.resolved_scope,
            root_api_path=self.root_api_path,
            identifier=identifier,
            kind=kind,
            idp_scope=self.idp_scope,
        )

        response = self._client._put(
            url, params=self.default_params, body=self._wrapped_body(body), response_model=None
        )

        unwrapped = self._client._unwrap_response(key_type=self.unwrap_key, raw_data=response)
        return EntityResponse(**unwrapped)

    def delete(self, identifier: str, kind: str, scope: Scope | None = None) -> dict | None:
        """Delete an entity.

        Args:
            identifier: Entity identifier.
            kind: Entity kind.
            scope: Scope containing resource scope. If None, uses client default scope.

        Returns:
            dict | None: Response data (typically empty for DELETE).

        Raises:
            ScopeNotSetError: If scope cannot be resolved.
            ApiError: For non-2xx responses.
        """
        self.resolved_scope = scope
        url = self._client._build_url(
            "{root_api_path}/{idp_scope}/{kind}/{identifier}",
            self.resolved_scope,
            root_api_path=self.root_api_path,
            identifier=identifier,
            kind=kind,
            idp_scope=self.idp_scope,
        )
        return self._client._delete(url, params=self.default_params, response_model=None)
