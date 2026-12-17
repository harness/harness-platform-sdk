Module harness_platform_sdk.code_api.code_repos
===============================================
CodeRepos API client for Harness SDK.

Provides CRUD operations for CodeRepo resources.

Classes
-------

`CodeRepoApi(client: HarnessClient)`
:   API client for CodeRepo operations.
    
    Initialize CodeReposApi with HarnessClient.
    
    Args:
        client: HarnessClient instance for making requests.

    ### Instance variables

    `default_params`
    :   Get the Default Request Parameters configuration.

    `resolved_scope`
    :   Get the Resolved Scope configuration.

    `root_api_path: str`
    :   Root API path for code repositories.

    `should_wrap: bool`
    :   Whether to wrap request bodies.

    `unwrap_key: str`
    :   Unwrap key for response data.

    `wrap_key: str`
    :   Wrap key for request bodies.

    ### Methods

    `create(self, body: CodeRepoCreateRequest, scope: Scope | None = None) ‑> harness_platform_sdk.models.code_api.code_repos.CodeRepoResponse`
    :   Create a new CodeRepo.
        
        Args:
            body: CodeRepoCreateRequest request with required fields.
            scope: Scope containing resource scope. If None, uses client default scope.
            scope: Scope containing org. If None, uses client default scope.
        
        Returns:
            CodeRepoResponse: The created CodeRepo.
        
        Raises:
            ScopeNotSetError: If scope cannot be resolved.
            ApiError: For non-2xx responses.

    `delete(self, identifier: str, scope: Scope | None = None) ‑> None`
    :   Delete a CodeRepo.
        
        Args:
            identifier: CodeRepo identifier.
            scope: Scope containing resource scope. If None, uses client default scope.
        
        Raises:
            ScopeNotSetError: If scope cannot be resolved.
            ApiError: For non-2xx responses.

    `get(self, identifier: str, scope: Scope | None = None) ‑> harness_platform_sdk.models.code_api.code_repos.CodeRepoResponse`
    :   Get a single CodeRepo by ID.
        
        Args:
            identifier: Coderepos identifier.
            scope: Scope containing resource scope. If None, uses client default scope.
        
        Returns:
            CodeRepoResponse: The requested CodeRepo.
        
        Raises:
            ScopeNotSetError: If scope cannot be resolved.
            ApiError: For non-2xx responses.

    `list(self, scope: Scope | None = None, **kwargs) ‑> Iterator[harness_platform_sdk.models.code_api.code_repos.CodeRepoResponse]`
    :   List CodeRepos in the specified organization.
        
        Args:
            scope: Scope containing org. If None, uses client default scope.
            **kwargs: Additional query parameters (e.g., searchTerm).
        
        Yields:
            CodeRepoResponse: Individual CodeRepo items across all pages.
        
        Raises:
            ScopeNotSetError: If scope cannot be resolved.

    `update(self, identifier: str, body: CodeRepoCreateRequest, scope: Scope | None = None) ‑> harness_platform_sdk.models.code_api.code_repos.CodeRepoResponse`
    :   Update an existing CodeRepo.
        
        Args:
            identifier: CodeRepo identifier.
            body: CodeRepoCreateRequest request with updated fields.
            scope: Scope containing resource scope. If None, uses client default scope.
        
        Returns:
            CodeRepoResponse: The updated CodeRepo.
        
        Raises:
            ScopeNotSetError: If scope cannot be resolved.
            ApiError: For non-2xx responses.