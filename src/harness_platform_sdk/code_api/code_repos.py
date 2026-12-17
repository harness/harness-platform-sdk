"""CodeRepos API client for Harness SDK.

Provides CRUD operations for CodeRepo resources.
"""

from __future__ import annotations

from collections.abc import Iterator

import yaml

from harness_platform_sdk.client import HarnessClient
from harness_platform_sdk.models.code_api.code_repos import (
    CodeRepoCreateRequest,
    CodeRepoResponse,
)
from harness_platform_sdk.pagination import PaginationStyle
from harness_platform_sdk.scope import Scope


class CodeRepoApi:
    """API client for CodeRepo operations."""

    def __init__(self, client: HarnessClient) -> None:
        """Initialize CodeReposApi with HarnessClient.

        Args:
            client: HarnessClient instance for making requests.
        """
        self._client = client

    @property
    def root_api_path(self) -> str:
        """Root API path for code repositories."""
        return "/code/api/v1/repos"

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
        self, body: CodeRepoCreateRequest, is_yaml: bool | None = False
    ) -> dict | str:
        """Resolve and wrap the body payload to additionally inject scope details into the payload."""
        body_dict = body.model_dump(exclude_none=True)

        if "accountIdentifier" not in body_dict or body_dict["accountIdentifier"] is None:
            body_dict["accountIdentifier"] = self.resolved_scope.account_id
        if "orgIdentifier" not in body_dict or body_dict["orgIdentifier"] is None:
            body_dict["orgIdentifier"] = self.resolved_scope.org
        if "projectIdentifier" not in body_dict or body_dict["projectIdentifier"] is None:
            body_dict["projectIdentifier"] = self.resolved_scope.project
        if "repo_license" in body_dict:
            body_dict["license"] = body_dict["repo_license"]

        response = {self.wrap_key: body_dict}

        if not self.should_wrap or self.wrap_key is None:
            return body_dict

        if is_yaml:
            return yaml.dump(response)

        return response

    def _unwrapped_response(self, unwrapped_response: dict) -> CodeRepoResponse:
        """Resolve and wrap the body payload to additionally inject scope details into the payload."""
        # 2026-04-20
        # NOTE: This is a workaround because the payload doesn't return a completely standardized
        # response. Therefore, we need to construct one.
        response_obj = unwrapped_response
        # if "yaml" in unwrapped_response:
        #     raw_response_yaml = yaml.safe_load(unwrapped_response["yaml"])
        #     if "service" in raw_response_yaml:
        #         if "serviceDefinition" in raw_response_yaml["service"]:
        #             service_definition = raw_response_yaml["service"]["serviceDefinition"]
        #             response_obj["type"] = service_definition["type"]
        #             if "spec" in service_definition:
        #                 spec_definition = service_definition["spec"]
        #                 if "manifests" in spec_definition:
        #                     if not spec_definition["manifests"]:
        #                         response_obj["manifests"] = []
        #                     else:
        #                         response_obj["manifests"] = spec_definition["manifests"]
        #                 if "artifacts" in spec_definition:
        #                     if not spec_definition["artifacts"]:
        #                         response_obj["artifacts"] = []
        #                     else:
        #                         response_obj["artifacts"] = spec_definition["artifacts"]
        #     del response_obj["yaml"]
        return CodeRepoResponse(**response_obj)

    def list(self, scope: Scope | None = None, **kwargs) -> Iterator[CodeRepoResponse]:
        """List CodeRepos in the specified organization.

        Args:
            scope: Scope containing org. If None, uses client default scope.
            **kwargs: Additional query parameters (e.g., searchTerm).

        Yields:
            CodeRepoResponse: Individual CodeRepo items across all pages.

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
            response_model=CodeRepoResponse,
            pagination_style=PaginationStyle.OFFSET,  # per pagination_inventory.md
            scope=self.resolved_scope,
            unwrap_field=self.unwrap_key,  # API wraps each item in a "self.unwrap_key" field
        )

    def get(self, identifier: str, scope: Scope | None = None) -> CodeRepoResponse:
        """Get a single CodeRepo by ID.

        Args:
            identifier: Coderepos identifier.
            scope: Scope containing resource scope. If None, uses client default scope.

        Returns:
            CodeRepoResponse: The requested CodeRepo.

        Raises:
            ScopeNotSetError: If scope cannot be resolved.
            ApiError: For non-2xx responses.
        """
        self.resolved_scope = scope  # type: ignore[assignment]
        url = self._client._build_url(
            "{root_api_path}/{identifier}",
            self.resolved_scope,
            root_api_path=self.root_api_path,
            identifier=identifier,
        )

        response = self._client._get(url, params=self.default_params, response_model=None)  # type: ignore[arg-type]
        if not response:
            return {}

        return_wrapper = {
            "accountIdentifier": self.resolved_scope.account_id,
            "orgIdentifier": self.resolved_scope.org,
            "projectIdentifier": self.resolved_scope.project,
        }
        response = response | return_wrapper  # type: ignore[operator]

        return CodeRepoResponse(**response)  # type: ignore[arg-type]

    def create(self, body: CodeRepoCreateRequest, scope: Scope | None = None) -> CodeRepoResponse:
        """Create a new CodeRepo.

        Args:
            body: CodeRepoCreateRequest request with required fields.
            scope: Scope containing resource scope. If None, uses client default scope.
            scope: Scope containing org. If None, uses client default scope.

        Returns:
            CodeRepoResponse: The created CodeRepo.

        Raises:
            ScopeNotSetError: If scope cannot be resolved.
            ApiError: For non-2xx responses.
        """
        self.resolved_scope = scope  # type: ignore[assignment]
        url = self._client._build_url(
            "{root_api_path}",
            self.resolved_scope,
            root_api_path=self.root_api_path,
        )

        response = self._client._post(
            url, params=self.default_params, body=self._wrapped_body(body), response_model=None  # type: ignore[arg-type]
        )

        return CodeRepoResponse(**response)  # type: ignore[arg-type]

    def update(
        self,
        identifier: str,
        body: CodeRepoCreateRequest,
        scope: Scope | None = None,
    ) -> CodeRepoResponse:
        """Update an existing CodeRepo.

        Args:
            identifier: CodeRepo identifier.
            body: CodeRepoCreateRequest request with updated fields.
            scope: Scope containing resource scope. If None, uses client default scope.

        Returns:
            CodeRepoResponse: The updated CodeRepo.

        Raises:
            ScopeNotSetError: If scope cannot be resolved.
            ApiError: For non-2xx responses.
        """
        self.resolved_scope = scope  # type: ignore[assignment]
        url = self._client._build_url(
            "{root_api_path}/{identifier}",
            self.resolved_scope,
            root_api_path=self.root_api_path,
            identifier=identifier,
        )

        response = self._client._patch(
            url, params=self.default_params, body=self._wrapped_body(body), response_model=None  # type: ignore[arg-type]
        )

        # Payload returned is minimal and must be refreshed via GET operation
        return self.get(identifier=identifier)

    def delete(self, identifier: str, scope: Scope | None = None) -> None:
        """Delete a CodeRepo.

        Args:
            identifier: CodeRepo identifier.
            scope: Scope containing resource scope. If None, uses client default scope.

        Raises:
            ScopeNotSetError: If scope cannot be resolved.
            ApiError: For non-2xx responses.
        """
        self.resolved_scope = scope  # type: ignore[assignment]
        url = self._client._build_url(
            "{root_api_path}/{identifier}",
            self.resolved_scope,
            root_api_path=self.root_api_path,
            identifier=identifier,
        )
        self._client._delete(url, params=self.default_params, response_model=None)  # type: ignore[arg-type]
