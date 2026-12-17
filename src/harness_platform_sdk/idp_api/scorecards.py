"""Scorecards API client for Harness SDK.

Provides CRUD operations for scorecards resources.
"""

from __future__ import annotations

from collections.abc import Iterator

import yaml

from harness_platform_sdk.client import HarnessClient
from harness_platform_sdk.models.idp_api.scorecards import (
    ScorecardCreateRequest,
    ScorecardResponse,
    ScorecardResponseBase,
)
from harness_platform_sdk.pagination import PaginationStyle
from harness_platform_sdk.scope import Scope


class ScorecardApi:
    """API client for scorecards operations."""

    def __init__(self, client: HarnessClient) -> None:
        """Initialize ScorecardApi with HarnessClient.

        Args:
            client: HarnessClient instance for making requests.
        """
        self._client = client

    @property
    def root_api_path(self) -> str:
        """Return the root API path for scorecards."""
        return "/gateway/v1/scorecards"

    @property
    def wrap_key(self) -> str:
        """Return the wrap key for the response."""
        return "scorecard"

    @property
    def unwrap_key(self) -> str:
        """Return the unwrap key for the response."""
        return "scorecard"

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

    def _wrapped_body(self, body: ScorecardCreateRequest, is_yaml: bool | None = False) -> dict:
        """Resolve and wrap the body payload to additionally inject scope details into the payload."""
        body = body.model_dump(exclude_none=True)

        if "accountIdentifier" not in body or body["accountIdentifier"] is None:
            body["accountIdentifier"] = self.resolved_scope.account_id
        if "orgIdentifier" not in body or body["orgIdentifier"] is None:
            body["orgIdentifier"] = self.resolved_scope.org
        if "projectIdentifier" not in body or body["projectIdentifier"] is None:
            body["projectIdentifier"] = self.resolved_scope.project
        if "scorecard_filter" in body:
            body["filter"] = body["scorecard_filter"]
            del body["scorecard_filter"]
        if "scorecard_checks" in body:
            scorecard_checks = body["scorecard_checks"]
            del body["scorecard_checks"]

        response = {self.wrap_key: body}
        if scorecard_checks:
            response["checks"] = scorecard_checks

        if not self.should_wrap or self.wrap_key is None:
            return body

        if is_yaml:
            return yaml.dump(response)

        return response

    def _unwrapped_response_handler(self, unwrapped_response: dict) -> dict:
        """Resolve and wrap the body payload to additionally inject scope details into the payload."""  # noqa: D102
        # 2026-04-20
        # NOTE: This is a workaround because the payload doesn't return a completely standardized
        # response. Therefore, we need to construct one.
        response_obj = unwrapped_response
        if self.unwrap_key in unwrapped_response:
            response_obj = unwrapped_response[self.unwrap_key]
        if "accountIdentifier" in unwrapped_response:
            response_obj["accountIdentifier"] = unwrapped_response["accountIdentifier"]
        if "orgIdentifier" in unwrapped_response:
            response_obj["orgIdentifier"] = unwrapped_response["orgIdentifier"]
        if "projectIdentifier" in unwrapped_response:
            response_obj["projectIdentifier"] = unwrapped_response["projectIdentifier"]
        if "checks" in response_obj:
            response_obj["scorecard_checks"] = response_obj["checks"]
        if "checks" in unwrapped_response:
            response_obj["scorecard_checks"] = unwrapped_response["checks"]
        return response_obj

    def _unwrapped_response(self, unwrapped_response: dict) -> ScorecardResponse:
        """Resolve and wrap the body payload to additionally inject scope details into the payload."""  # noqa: D102
        response = self._unwrapped_response_handler(unwrapped_response)
        if "filter" in response:
            response["scorecard_filter"] = response["filter"]
            del response["filter"]
        return ScorecardResponse(**response)

    def _unwrapped_aggregated_response(self, unwrapped_response: dict) -> ScorecardResponseBase:
        """Flatten aggregated API response by extracting entity data and computing overall score.

        Extracts identifier/kind from nested entity, collects scores, and computes average.
        """
        return ScorecardResponseBase(**self._unwrapped_response_handler(unwrapped_response))

    def list(self, scope: Scope | None = None, **kwargs) -> Iterator[ScorecardResponse]:
        """List scorecardss in the specified organization.

        Args:
            scope: Scope containing org. If None, uses client default scope.
            **kwargs: Additional query parameters (e.g., searchTerm).

        Yields:
            ScorecardResponse: Individual scorecards items across all pages.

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
            response_model=None,  # ScorecardResponse,
            pagination_style=PaginationStyle.OFFSET,  # per pagination_inventory.md
            scope=self.resolved_scope,
        )

        return iter([self._unwrapped_aggregated_response(elem) for elem in outputs])

    def get(self, identifier: str, scope: Scope | None = None) -> ScorecardResponse:
        """Get a single scorecards by ID.

        Args:
            identifier: Scorecard identifier.
            scope: Scope containing resource scope. If None, uses client default scope.

        Returns:
            ScorecardResponse: The requested scorecards.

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

        response = self._client._get(url, params=self.default_params, response_model=None)
        if not response:
            return {}

        return_wrapper = {
            "accountIdentifier": self.resolved_scope.account_id,
            "orgIdentifier": self.resolved_scope.org,
            "projectIdentifier": self.resolved_scope.project,
        }
        response = response | return_wrapper

        return self._unwrapped_response(response)

    def create(self, body: ScorecardCreateRequest, scope: Scope | None = None) -> ScorecardResponse:
        """Create a new scorecards.

        Args:
            body: ScorecardCreateRequest request with required fields.
            scope: Scope containing resource scope. If None, uses client default scope.
            scope: Scope containing org. If None, uses client default scope.

        Returns:
            ScorecardResponse: The created scorecards.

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

        return self.get(identifier=body.identifier, scope=scope)

    def update(
        self,
        identifier: str,
        body: ScorecardCreateRequest,
        scope: Scope | None = None,
    ) -> ScorecardResponse:
        """Update an existing scorecards.

        Args:
            identifier: scorecards identifier.
            body: ScorecardCreateRequest request with updated fields.
            scope: Scope containing resource scope. If None, uses client default scope.

        Returns:
            ScorecardResponse: The updated scorecards.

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

        return self.get(identifier=body.identifier, scope=scope)

    def delete(self, identifier: str, scope: Scope | None = None) -> dict | None:
        """Delete a scorecards.

        Args:
            identifier: scorecards identifier.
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
        return self._client._delete(url, params=self.default_params, response_model=None)
