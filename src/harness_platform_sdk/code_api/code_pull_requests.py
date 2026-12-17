"""CodePullRequests API client for Harness SDK.

Provides CRUD operations for CodePullRequest resources.
"""

from __future__ import annotations

from collections.abc import Iterator

import yaml

from harness_platform_sdk.client import HarnessClient, HarnessConfigException
from harness_platform_sdk.models.code_api.code_pull_requests import (
    CodePullRequestCreateRequest,
    CodePullRequestResponse,
)
from harness_platform_sdk.pagination import PaginationStyle
from harness_platform_sdk.scope import Scope


class CodePullRequestApi:
    """API client for CodePullRequest operations."""

    def __init__(self, client: HarnessClient) -> None:
        """Initialize CodePullRequestsApi with HarnessClient.

        Args:
            client: HarnessClient instance for making requests.
        """
        self._client = client

    @property
    def root_api_path(self) -> str:
        """Root API path."""
        return "/code/api/v1"

    @property
    def wrap_key(self) -> str:
        """Wrap key."""
        return ""

    @property
    def unwrap_key(self) -> str:
        """Wrap key."""
        return "pull_request"

    @property
    def should_wrap(self) -> bool:
        """Whether to wrap."""
        return False

    @property
    def default_params(self):
        """Get the Default Request Parameters configuration."""
        return getattr(self, "_default_params", None)

    @default_params.setter
    def default_params(self, resolved: Scope) -> None:  # type: ignore[override]
        """Resolve Scope Variables and Set Default Params.

        Args:
            resolved: Call-time scope (takes precedence).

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
        self, body: CodePullRequestCreateRequest, is_yaml: bool | None = False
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

    def _unwrapped_response(self, unwrapped_response: dict) -> CodePullRequestResponse:
        """Resolve and wrap the body payload to additionally inject scope details into the payload."""
        # 2026-04-20
        # NOTE: This is a workaround because the payload doesn't return a completely standardized
        # response. Therefore, we need to construct one.
        response_obj = unwrapped_response
        pr_url = "/".join(
            [
                self._client._config.base_url,
                "ng/account",
                unwrapped_response["accountIdentifier"],
                "all/code",
            ]
        )
        if self.unwrap_key in unwrapped_response:
            response_obj = unwrapped_response[self.unwrap_key]
        if "repository" in unwrapped_response:
            response_obj["repository_identifier"] = unwrapped_response["repository"]["identifier"]
            response_obj["repository"] = unwrapped_response["repository"]
        if "accountIdentifier" in unwrapped_response:
            response_obj["accountIdentifier"] = unwrapped_response["accountIdentifier"]
        if (
            "orgIdentifier" in unwrapped_response
            and unwrapped_response["orgIdentifier"] is not None
        ):
            response_obj["orgIdentifier"] = unwrapped_response["orgIdentifier"]
            pr_url = "/".join([pr_url, "orgs", response_obj["orgIdentifier"]])
        if (
            "projectIdentifier" in unwrapped_response
            and unwrapped_response["projectIdentifier"] is not None
        ):
            response_obj["projectIdentifier"] = unwrapped_response["projectIdentifier"]
            pr_url = "/".join([pr_url, "projects", response_obj["projectIdentifier"]])
        response_obj["pull_request_url"] = "/".join(
            [
                pr_url,
                "repos",
                response_obj["repository_identifier"],
                "pulls",
                str(response_obj["number"]),
            ]
        )
        return CodePullRequestResponse(**response_obj)

    def list(
        self, repository_identifier: str | None = None, scope: Scope | None = None, **kwargs
    ) -> Iterator[CodePullRequestResponse]:
        """List CodePullRequests in the specified organization.

        Args:
            repository_identifier: Repository identifier to filter by. If None, returns all repositories.
            scope: Scope containing org. If None, uses client default scope.
            **kwargs: Additional query parameters (e.g., searchTerm).

        Yields:
            CodePullRequestResponse: Individual CodePullRequest items across all pages.

        Raises:
            ScopeNotSetError: If scope cannot be resolved.
        """
        self.resolved_scope = scope  # type: ignore[assignment]
        kwargs.update(self.default_params)

        url = self._client._build_url(
            "{root_api_path}/pullreq",
            self.resolved_scope,
            root_api_path=self.root_api_path,
        )
        outputs = self._client._paginate(
            url,  # type: ignore[arg-type]
            params=kwargs,
            response_model=None,  # CodePullRequestResponse,
            pagination_style=PaginationStyle.OFFSET,  # per pagination_inventory.md
            scope=self.resolved_scope,
        )
        if repository_identifier:
            outputs = [  # type: ignore[assignment]
                response
                for response in outputs
                if response["repository"]["identifier"] == repository_identifier
            ]

        return (self._unwrapped_response(elem) for elem in outputs)  # type: ignore[return-value]

    def get(
        self, identifier: str, repository_identifier: str, scope: Scope | None = None
    ) -> CodePullRequestResponse:
        """Get a single CodePullRequest by ID.

        Args:
            identifier: CodePullRequest identifier.
            repository_identifier: Repository identifier for the pull request.
            scope: Scope containing resource scope. If None, uses client default scope.

        Returns:
            CodePullRequestResponse: The requested CodePullRequest.

        Raises:
            ScopeNotSetError: If scope cannot be resolved.
            ApiError: For non-2xx responses.
        """
        self.resolved_scope = scope  # type: ignore[assignment]
        url = self._client._build_url(
            "{root_api_path}/repos/{repo_identifier}/pullreq/{identifier}",
            self.resolved_scope,
            root_api_path=self.root_api_path,
            identifier=identifier,
            repo_identifier=repository_identifier,
        )

        response = self._client._get(url, params=self.default_params, response_model=None)  # type: ignore[arg-type]

        if not response:
            return {}

        return_wrapper = {
            "accountIdentifier": self.resolved_scope.account_id,
            "orgIdentifier": self.resolved_scope.org,
            "projectIdentifier": self.resolved_scope.project,
            "repository_identifier": repository_identifier,
        }
        response = {**response, **return_wrapper} if isinstance(response, dict) else {**return_wrapper}  # type: ignore[arg-type]

        return self._unwrapped_response(response)

    def get_open_by_filter(
        self,
        repository_identifier: str,
        source_branch: str,
        target_branch: str,
        scope: Scope | None = None,
    ) -> CodePullRequestResponse:
        """Get a single CodePullRequest by ID.

        Args:
            repository_identifier: Repository identifier to filter by.
            source_branch: Source branch name to filter by.
            target_branch: Target branch name to filter by.
            scope: Scope containing resource scope. If None, uses client default scope.

        Returns:
            CodePullRequestResponse: The requested CodePullRequest.

        Raises:
            ScopeNotSetError: If scope cannot be resolved.
            ApiError: For non-2xx responses.
        """
        pull_requests = []
        for elem in self.list(
            repository_identifier=repository_identifier,
            source_branch=source_branch,
            target_branch=target_branch,
            state=["open"],
            scope=scope,
        ):
            pull_requests.append(elem)

        if len(pull_requests) <= 0:
            raise ValueError("No pull requests found matching the filter criteria")
        if len(pull_requests) > 1:
            raise HarnessConfigException(
                f"Unexpected filter result when searching for Pull Requests using source_branch={source_branch} and target_branch={target_branch}. Found {len(pull_requests)} results"
            )
        return self.get(
            identifier=pull_requests[0].identifier,  # type: ignore[arg-type]
            repository_identifier=pull_requests[0].repository_identifier,
            scope=scope,
        )

    def create(
        self, body: CodePullRequestCreateRequest, scope: Scope | None = None
    ) -> CodePullRequestResponse:
        """Create a new CodePullRequest.

        Args:
            body: CodePullRequestCreateRequest request with required fields.
            scope: Scope containing resource scope. If None, uses client default scope.
            scope: Scope containing org. If None, uses client default scope.

        Returns:
            CodePullRequestResponse: The created CodePullRequest.

        Raises:
            ScopeNotSetError: If scope cannot be resolved.
            ApiError: For non-2xx responses.
        """
        self.resolved_scope = scope  # type: ignore[assignment]
        url = self._client._build_url(
            "{root_api_path}/repos/{repo_identifier}/pullreq",
            self.resolved_scope,
            root_api_path=self.root_api_path,
            repo_identifier=body.repository_identifier,
        )

        response = self._client._post(
            url, params=self.default_params, body=self._wrapped_body(body), response_model=None  # type: ignore[arg-type]
        )
        return self.get(
            identifier=str(response["number"]),  # type: ignore[index]
            repository_identifier=body.repository_identifier,
            scope=scope,
        )
        self._client._display_payload(response)
        print()
        print("******************")
        print()
        unwrapped = self._client._unwrap_response(key_type=self.unwrap_key, raw_data=response)
        self._client._display_payload(unwrapped)
        return CodePullRequestResponse(**response)

    def update(
        self,
        identifier: str,
        body: CodePullRequestCreateRequest,
        scope: Scope | None = None,
    ) -> CodePullRequestResponse:
        """Update an existing CodePullRequest.

        Args:
            identifier: CodePullRequest identifier.
            body: CodePullRequestCreateRequest request with updated fields.
            scope: Scope containing resource scope. If None, uses client default scope.

        Returns:
            CodePullRequestResponse: The updated CodePullRequest.

        Raises:
            ScopeNotSetError: If scope cannot be resolved.
            ApiError: For non-2xx responses.
        """
        self.resolved_scope = scope  # type: ignore[assignment]
        url = self._client._build_url(
            "{root_api_path}/repos/{repo_identifier}/pullreq/{identifier}",
            self.resolved_scope,
            root_api_path=self.root_api_path,
            identifier=identifier,
            repo_identifier=body.repository_identifier,
        )

        response = self._client._patch(
            url, params=self.default_params, body=self._wrapped_body(body), response_model=None  # type: ignore[arg-type]
        )

        if body.state is not None:
            return self.update_state(
                identifier=identifier,
                repository_identifier=body.repository_identifier,
                is_draft=body.is_draft,
                state=body.state,
                scope=scope,
            )
        return self.get(
            identifier=identifier, repository_identifier=body.repository_identifier, scope=scope
        )

    def update_state(
        self,
        identifier: str,
        repository_identifier: str,
        state: str,
        is_draft: bool | None = False,
        scope: Scope | None = None,
    ) -> CodePullRequestResponse:
        """Update an existing CodePullRequest.

        Args:
            identifier: CodePullRequest identifier.
            repository_identifier: Repository identifier for the pull request.
            state: Desired state for the pull request.
            is_draft: Whether the pull request is a draft.
            scope: Scope containing resource scope. If None, uses client default scope.

        Returns:
            CodePullRequestResponse: The updated CodePullRequest.

        Raises:
            ScopeNotSetError: If scope cannot be resolved.
            ApiError: For non-2xx responses.
        """
        self.resolved_scope = scope  # type: ignore[assignment]
        if state not in ["open", "merged", "closed"]:
            raise HarnessConfigException(
                f"Invalid state '{state}' provided. Supported values are 'open', 'merged' or 'closed'"
            )
        url = self._client._build_url(
            "{root_api_path}/repos/{repo_identifier}/pullreq/{identifier}/state",
            self.resolved_scope,
            root_api_path=self.root_api_path,
            identifier=identifier,
            repo_identifier=repository_identifier,
        )

        payload = {"is_draft": is_draft, "state": state}

        response = self._client._post(
            url, params=self.default_params, body=payload, response_model=None  # type: ignore[arg-type]
        )

        return self.get(
            identifier=identifier, repository_identifier=repository_identifier, scope=scope
        )

    def delete(
        self, identifier: str, repository_identifier: str, scope: Scope | None = None
    ) -> CodePullRequestResponse:  # type: ignore[override]
        """Delete a CodePullRequest.

        Args:
            identifier: CodePullRequest identifier.
            repository_identifier: Repository identifier.
            scope: Scope containing resource scope. If None, uses client default scope.

        Returns:
            CodePullRequestResponse: The updated CodePullRequest.

        Raises:
            ScopeNotSetError: If scope cannot be resolved.
            ApiError: For non-2xx responses.
        """
        return self.update_state(
            identifier=identifier,
            repository_identifier=repository_identifier,
            is_draft=False,
            state="closed",
            scope=scope,
        )
