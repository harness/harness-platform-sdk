Module harness_platform_sdk.code_api.code_pull_requests
=======================================================
CodePullRequests API client for Harness SDK.

Provides CRUD operations for CodePullRequest resources.

Classes
-------

`CodePullRequestApi(client: HarnessClient)`
:   API client for CodePullRequest operations.
    
    Initialize CodePullRequestsApi with HarnessClient.
    
    Args:
        client: HarnessClient instance for making requests.

    ### Instance variables

    `default_params`
    :   Get the Default Request Parameters configuration.

    `resolved_scope`
    :   Get the Resolved Scope configuration.

    `root_api_path: str`
    :   Root API path.

    `should_wrap: bool`
    :   Whether to wrap.

    `unwrap_key: str`
    :   Wrap key.

    `wrap_key: str`
    :   Wrap key.

    ### Methods

    `create(self, body: CodePullRequestCreateRequest, scope: Scope | None = None) ‑> harness_platform_sdk.models.code_api.code_pull_requests.CodePullRequestResponse`
    :   Create a new CodePullRequest.
        
        Args:
            body: CodePullRequestCreateRequest request with required fields.
            scope: Scope containing resource scope. If None, uses client default scope.
            scope: Scope containing org. If None, uses client default scope.
        
        Returns:
            CodePullRequestResponse: The created CodePullRequest.
        
        Raises:
            ScopeNotSetError: If scope cannot be resolved.
            ApiError: For non-2xx responses.

    `delete(self, identifier: str, repository_identifier: str, scope: Scope | None = None) ‑> harness_platform_sdk.models.code_api.code_pull_requests.CodePullRequestResponse`
    :   Delete a CodePullRequest.
        
        Args:
            identifier: CodePullRequest identifier.
            repository_identifier: Repository identifier.
            scope: Scope containing resource scope. If None, uses client default scope.
        
        Returns:
            CodePullRequestResponse: The updated CodePullRequest.
        
        Raises:
            ScopeNotSetError: If scope cannot be resolved.
            ApiError: For non-2xx responses.

    `get(self, identifier: str, repository_identifier: str, scope: Scope | None = None) ‑> harness_platform_sdk.models.code_api.code_pull_requests.CodePullRequestResponse`
    :   Get a single CodePullRequest by ID.
        
        Args:
            identifier: CodePullRequest identifier.
            repository_identifier: Repository identifier for the pull request.
            scope: Scope containing resource scope. If None, uses client default scope.
        
        Returns:
            CodePullRequestResponse: The requested CodePullRequest.
        
        Raises:
            ScopeNotSetError: If scope cannot be resolved.
            ApiError: For non-2xx responses.

    `get_open_by_filter(self, repository_identifier: str, source_branch: str, target_branch: str, scope: Scope | None = None) ‑> harness_platform_sdk.models.code_api.code_pull_requests.CodePullRequestResponse`
    :   Get a single CodePullRequest by ID.
        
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

    `list(self, repository_identifier: str | None = None, scope: Scope | None = None, **kwargs) ‑> Iterator[harness_platform_sdk.models.code_api.code_pull_requests.CodePullRequestResponse]`
    :   List CodePullRequests in the specified organization.
        
        Args:
            repository_identifier: Repository identifier to filter by. If None, returns all repositories.
            scope: Scope containing org. If None, uses client default scope.
            **kwargs: Additional query parameters (e.g., searchTerm).
        
        Yields:
            CodePullRequestResponse: Individual CodePullRequest items across all pages.
        
        Raises:
            ScopeNotSetError: If scope cannot be resolved.

    `update(self, identifier: str, body: CodePullRequestCreateRequest, scope: Scope | None = None) ‑> harness_platform_sdk.models.code_api.code_pull_requests.CodePullRequestResponse`
    :   Update an existing CodePullRequest.
        
        Args:
            identifier: CodePullRequest identifier.
            body: CodePullRequestCreateRequest request with updated fields.
            scope: Scope containing resource scope. If None, uses client default scope.
        
        Returns:
            CodePullRequestResponse: The updated CodePullRequest.
        
        Raises:
            ScopeNotSetError: If scope cannot be resolved.
            ApiError: For non-2xx responses.

    `update_state(self, identifier: str, repository_identifier: str, state: str, is_draft: bool | None = False, scope: Scope | None = None) ‑> harness_platform_sdk.models.code_api.code_pull_requests.CodePullRequestResponse`
    :   Update an existing CodePullRequest.
        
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