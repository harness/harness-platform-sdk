"""Catalog Custom Properties API client for Harness SDK.

Provides CRUD operations for catalog custom property resources.
"""

from __future__ import annotations

from collections.abc import Iterator

import yaml

from harness_platform_sdk.client import HarnessClient
from harness_platform_sdk.models.idp_api.catalog_custom_properties import (
    CatalogCustomPropertyCreateRequest,
    CatalogCustomPropertyResponse,
    CatalogCustomPropertyResponseByEntity,
)
from harness_platform_sdk.pagination import PaginationStyle
from harness_platform_sdk.scope import Scope


class CatalogCustomPropertyApi:
    """API client for catalog_custom_properties operations."""

    def __init__(self, client: HarnessClient) -> None:
        """Initialize CatalogCustomPropertyApi with HarnessClient.

        Args:
            client: HarnessClient instance for making requests.
        """
        self._client = client

    @property
    def root_api_path(self) -> str:
        """Get the root API path for catalog custom property endpoints.

        Returns:
            str: The base API path for catalog custom property operations.
        """
        return "/v1/catalog/custom-properties"

    @property
    def wrap_key(self) -> str:
        """Get the wrap key for catalog custom property request bodies.

        Returns:
            str: The key used to wrap catalog custom property data in API requests, or None if not used.
        """
        return None

    @property
    def unwrap_key(self) -> str:
        """Get the response unwrap key for catalog custom property data.

        Returns:
            str: The key used to extract catalog custom property data from API responses, or None if not needed.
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

    def generate_entity_ref(self, identifier: str, kind: str, **kwargs):
        """Generate a fully qualified entity reference in format 'kind:scope/identifier'."""
        return "/".join([":".join([kind, self.idp_scope]), identifier])

    def _wrapped_body(
        self, body: CatalogCustomPropertyCreateRequest, is_yaml: bool | None = False
    ) -> dict:
        """Prepare request body with scope identifiers and optional YAML serialization.

        Converts pydantic model to dict, fills in scope identifiers if missing.
        """
        body = body.model_dump(exclude_none=True)

        # Fill in scope identifiers if not provided in request
        if "accountIdentifier" not in body or body["accountIdentifier"] is None:
            body["accountIdentifier"] = self.resolved_scope.account_id
        if "orgIdentifier" not in body or body["orgIdentifier"] is None:
            body["orgIdentifier"] = self.resolved_scope.org
        if "projectIdentifier" not in body or body["projectIdentifier"] is None:
            body["projectIdentifier"] = self.resolved_scope.project

        response = {self.wrap_key: body}

        # Since wrap_key is None and should_wrap is False, return unwrapped body
        if not self.should_wrap or self.wrap_key is None:
            return body

        if is_yaml:
            return yaml.dump(response)

        return response

    def _unwrapped_response(self, unwrapped_response: dict) -> CatalogCustomPropertyResponse:
        """Convert API response to CatalogCustomPropertyResponse model."""
        # TODO: API response normalization may be needed if format changes in future
        response_obj = unwrapped_response
        return CatalogCustomPropertyResponse(**response_obj)

    def _unwrapped_aggregated_response(
        self, unwrapped_response: dict
    ) -> list[CatalogCustomPropertyResponse]:
        """Transform aggregated API response with entity_refs into individual property responses.

        Extracts kind and identifier from entity_ref and creates separate response objects.
        """
        response_obj = unwrapped_response
        outputs = []
        if "entity_refs" in response_obj:
            for entity_ref in response_obj["entity_refs"]:
                output_obj = response_obj.copy()
                # entity_ref format is "kind:scope/identifier" — extract components
                output_obj["kind"] = entity_ref["entity_ref"].split(":")[0]
                output_obj["identifier"] = entity_ref["entity_ref"].split("/")[1]
                output_obj["value"] = entity_ref["value"]
                del output_obj["entity_refs"]
                outputs.append(CatalogCustomPropertyResponse(**output_obj))
        return outputs

    def get_by_property(
        self, catalog_property: str, scope: Scope | None = None, **kwargs
    ) -> Iterator[CatalogCustomPropertyResponse]:
        """Get entities by custom_property in the specified organization.

        Args:
            catalog_property: String representation of the property to filter entities by.
            scope: Scope containing org. If None, uses client default scope.
            **kwargs: Additional query parameters (e.g., searchTerm).

        Yields:
            CatalogCustomPropertyResponse: Individual catalog_custom_properties items across all pages.

        Raises:
            ScopeNotSetError: If scope cannot be resolved.
        """
        self.resolved_scope = scope
        kwargs.update(self.default_params)
        kwargs["property"] = catalog_property

        url = self._client._build_url(
            "{root_api_path}/property",
            self.resolved_scope,
            root_api_path=self.root_api_path,
        )
        # return self._client._paginate(
        response = self._client._get(url, params=kwargs, response_model=None)
        return_wrapper = {
            "account_identifier": self.resolved_scope.account_id,
            "org_identifier": self.resolved_scope.org,
            "project_identifier": self.resolved_scope.project,
            "catalog_property": catalog_property,
        }
        response = response | return_wrapper

        return iter([elem for elem in self._unwrapped_aggregated_response(response)])

    def get_by_entity(
        self, identifier: str, kind: str, scope: Scope | None = None, **kwargs
    ) -> CatalogCustomPropertyResponseByEntity:
        """Get entities by custom_property in the specified organization.

        Args:
            identifier: Property identifier.
            kind: Entity kind.
            scope: Scope containing org. If None, uses client default scope.
            **kwargs: Additional query parameters (e.g., searchTerm).

        Yields:
            CatalogCustomPropertyResponse: Individual catalog_custom_properties items across all pages.

        Raises:
            ScopeNotSetError: If scope cannot be resolved.
        """
        self.resolved_scope = scope
        kwargs.update(self.default_params)
        kwargs.update({"entity_ref": "/".join([":".join([kind, self.idp_scope]), identifier])})

        url = self._client._build_url(
            "{root_api_path}/entity",
            self.resolved_scope,
            root_api_path=self.root_api_path,
        )

        # return self._client._paginate(
        response = self._client._get(url, params=kwargs, response_model=None)

        return_wrapper = {
            "account_identifier": self.resolved_scope.account_id,
            "org_identifier": self.resolved_scope.org,
            "project_identifier": self.resolved_scope.project,
            "identifier": identifier,
            "kind": kind,
        }
        response = response | return_wrapper

        return CatalogCustomPropertyResponseByEntity(**response)

    def create(
        self,
        body: CatalogCustomPropertyCreateRequest,
        dry_run: bool | None = False,
        scope: Scope | None = None,
    ) -> CatalogCustomPropertyResponse:
        """Create a new catalog custom property for an entity.

        Args:
            body: CatalogCustomPropertyCreateRequest with required fields.
            dry_run: If True, perform a dry run without persisting changes.
            scope: Scope containing resource scope. If None, uses client default scope.

        Returns:
            CatalogCustomPropertyResponse: The created property (returns input body).

        Raises:
            ScopeNotSetError: If scope cannot be resolved.
            ApiError: For non-2xx responses.
        """
        self.resolved_scope = scope
        url = self._client._build_url(
            "{root_api_path}/entity",
            self.resolved_scope,
            root_api_path=self.root_api_path,
        )

        payload = {
            "property": body.catalog_property,
            "value": body.value,
            "mode": body.mode,
        }
        payload["entity_ref"] = "/".join([":".join([body.kind, self.idp_scope]), body.identifier])

        response = self._client._post(
            url, params=self.default_params, body=payload, response_model=None
        )

        unwrapped = self._client._unwrap_response(key_type=self.unwrap_key, raw_data=response)
        return body

    def update(
        self,
        body: CatalogCustomPropertyCreateRequest,
        dry_run: bool | None = False,
        scope: Scope | None = None,
    ) -> CatalogCustomPropertyResponse:
        """Update an existing catalog_custom_properties.

        Args:
            body: CatalogCustomPropertyCreateRequest request with updated fields.
            dry_run: If True, perform a dry run without persisting changes.
            scope: Scope containing resource scope. If None, uses client default scope.

        Returns:
            CatalogCustomPropertyResponse: The updated catalog_custom_properties.

        Raises:
            ScopeNotSetError: If scope cannot be resolved.
            ApiError: For non-2xx responses.
        """
        self.resolved_scope = scope
        url = self._client._build_url(
            "{root_api_path}/entity",
            self.resolved_scope,
            root_api_path=self.root_api_path,
        )

        payload = {
            "property": body.catalog_property,
            "value": body.value,
            "mode": body.mode,
        }
        payload["entity_ref"] = "/".join([":".join([body.kind, self.idp_scope]), body.identifier])

        response = self._client._post(
            url, params=self.default_params, body=payload, response_model=None
        )

        unwrapped = self._client._unwrap_response(key_type=self.unwrap_key, raw_data=response)
        return body

    def delete(
        self,
        body: CatalogCustomPropertyCreateRequest,
        dry_run: bool | None = False,
        scope: Scope | None = None,
    ) -> dict | None:
        """Delete a catalog custom property from an entity.

        Args:
            body: CatalogCustomPropertyCreateRequest with entity/property identifiers.
            dry_run: If True, perform a dry run without persisting changes.
            scope: Scope containing resource scope. If None, uses client default scope.

        Returns:
            dict | None: Response data (typically empty for DELETE).

        Raises:
            ScopeNotSetError: If scope cannot be resolved.
            ApiError: For non-2xx responses.
        """
        self.resolved_scope = scope
        url = self._client._build_url(
            "{root_api_path}/entity", self.resolved_scope, root_api_path=self.root_api_path
        )
        payload = {
            "property": body.catalog_property,
        }
        payload["entity_ref"] = "/".join([":".join([body.kind, self.idp_scope]), body.identifier])
        return self._client._delete(
            url, params=self.default_params, body=payload, response_model=None
        )
