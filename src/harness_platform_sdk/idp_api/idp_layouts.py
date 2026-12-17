"""Idplayouts API client for Harness SDK.

Provides CRUD operations for idp_layouts resources.
"""

from __future__ import annotations

from collections.abc import Iterator

import yaml

from harness_platform_sdk.client import HarnessClient
from harness_platform_sdk.models.idp_api.idp_layouts import (
    IdpLayoutCreateRequest,
    IdpLayoutResponse,
)
from harness_platform_sdk.pagination import PaginationStyle
from harness_platform_sdk.scope import Scope


class IdpLayoutApi:
    """API client for idp_layouts operations."""

    def __init__(self, client: HarnessClient) -> None:
        """Initialize IdpLayoutApi with HarnessClient.

        Args:
            client: HarnessClient instance for making requests.
        """
        self._client = client

    @property
    def root_api_path(self) -> str:
        """Return the root API path for idp_layouts."""
        return "/gateway/v3/layout"

    @property
    def wrap_key(self) -> str:
        """Return the wrap key for the response."""
        return "yaml"

    @property
    def unwrap_key(self) -> str:
        """Return the unwrap key for the response."""
        return ""

    @property
    def should_wrap(self) -> bool:
        """Return whether response should be wrapped."""
        return False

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

    def _wrapped_body(self, body: IdpLayoutCreateRequest, is_yaml: bool | None = False) -> dict:
        """Resolve and wrap the body payload to additionally inject scope details into the payload."""
        body = body.model_dump(exclude_none=True)

        if "accountIdentifier" not in body or body["accountIdentifier"] is None:
            body["accountIdentifier"] = self.resolved_scope.account_id
        if "orgIdentifier" not in body or body["orgIdentifier"] is None:
            if self.resolved_scope.org:
                body["orgIdentifier"] = self.resolved_scope.org
        if "projectIdentifier" not in body or body["projectIdentifier"] is None:
            if self.resolved_scope.project:
                body["projectIdentifier"] = self.resolved_scope.project
        if "type" not in body or body["type"] is None:
            body["type"] = body["layout_type"]
            del body["layout_type"]
        if "display_name" not in body or body["display_name"] is None:
            body["display_name"] = body["name"]
            del body["layout_type"]
        if "yaml" not in body or body["yaml"] is None:
            body["yaml"] = yaml.dump({"page": {"name": body["type"], "tabs": body["layout_tabs"]}})
            body["default_yaml"] = body["yaml"]
            del body["layout_tabs"]
        if "identifier" in body:
            body["id"] = body["identifier"]
            del body["identifier"]
        response = {self.wrap_key: body}

        if not self.should_wrap or self.wrap_key is None:
            return body

        if is_yaml:
            return yaml.dump(response)

        return response

    def _unwrapped_response(self, unwrapped_response: dict) -> IdpLayoutResponse:
        """Resolve and wrap the body payload to additionally inject scope details into the payload."""
        # 2026-04-20
        # NOTE: This is a workaround because the payload doesn't return a completely standardized
        # response. Therefore, we need to construct one.
        response_obj = unwrapped_response
        if "type" in unwrapped_response:
            response_obj["layout_type"] = unwrapped_response["type"]
            del response_obj["type"]
        if "yaml" in unwrapped_response:
            raw_response_yaml = yaml.safe_load(unwrapped_response["yaml"])
            if "page" in raw_response_yaml:
                response_obj["layout_tabs"] = raw_response_yaml["page"].get("tabs", [])
            del response_obj["defaultYaml"]
            del response_obj["yaml"]
        return IdpLayoutResponse(**response_obj)

    def list(self, scope: Scope | None = None, **kwargs) -> Iterator[IdpLayoutResponse]:
        """List idp_layoutss in the specified organization.

        Args:
            scope: Scope containing org. If None, uses client default scope.
            **kwargs: Additional query parameters (e.g., searchTerm).

        Yields:
            IdpLayoutResponse: Individual idp_layouts items across all pages.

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
            response_model=None,  # IdpLayoutResponse,
            pagination_style=PaginationStyle.OFFSET,  # per pagination_inventory.md
            scope=self.resolved_scope,
        )

        return iter([self._unwrapped_response(elem) for elem in outputs])

    def get(self, identifier: str, scope: Scope | None = None) -> IdpLayoutResponse:
        """Get a single idp_layouts by ID.

        Args:
            identifier: Idplayout identifier.
            scope: Scope containing resource scope. If None, uses client default scope.

        Returns:
            IdpLayoutResponse: The requested idp_layouts.

        Raises:
            ScopeNotSetError: If scope cannot be resolved.
            ApiError: For non-2xx responses.
        """
        layouts = self.list(scope=scope)

        for elem in layouts:
            if elem.identifier == identifier or elem.name == identifier:
                return elem

        return {}

    def create(self, body: IdpLayoutCreateRequest, scope: Scope | None = None) -> IdpLayoutResponse:
        """Create a new idp_layouts.

        Args:
            body: IdpLayoutCreateRequest request with required fields.
            scope: Scope containing resource scope. If None, uses client default scope.
            scope: Scope containing org. If None, uses client default scope.

        Returns:
            IdpLayoutResponse: The created idp_layouts.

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

        return self.get(identifier=body.name, scope=scope)

    def update(
        self,
        body: IdpLayoutCreateRequest,
        scope: Scope | None = None,
    ) -> IdpLayoutResponse:
        """Update an existing idp_layouts.

        Args:
            body: IdpLayoutCreateRequest request with updated fields.
            scope: Scope containing resource scope. If None, uses client default scope.

        Returns:
            IdpLayoutResponse: The updated idp_layouts.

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

        return self.get(identifier=body.name, scope=scope)

    def delete(self, body: IdpLayoutCreateRequest, scope: Scope | None = None) -> dict | None:
        """Delete a idp_layouts.

        Args:
            body: IdpLayoutCreateRequest request with updated fields.
            scope: Scope containing resource scope. If None, uses client default scope.

        Returns:
            dict | None: Response data (typically empty for DELETE).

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
        return self._client._delete(url, body=body, params=self.default_params, response_model=None)
