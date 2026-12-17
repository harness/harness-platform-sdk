Module harness_platform_sdk.idp_api.idp_checks
==============================================
Checks API client for Harness SDK.

Provides CRUD operations for checks resources.

Classes
-------

`IdpCheckApi(client: HarnessClient)`
:   API client for checks operations.
    
    Initialize ChecksApi with HarnessClient.
    
    Args:
        client: HarnessClient instance for making requests.

    ### Instance variables

    `default_params`
    :   Get the Default Request Parameters configuration.

    `resolved_scope`
    :   Get the Resolved Scope configuration.

    `root_api_path: str`
    :   Return the root API path for checks.

    `should_wrap: bool`
    :   Return whether response should be wrapped.

    `unwrap_key: str`
    :   Return the unwrap key for the response.

    `wrap_key: str`
    :   Return the wrap key for the response.

    ### Methods

    `create(self, body: IdpCheckCreateRequest, scope: Scope | None = None) ‑> harness_platform_sdk.models.idp_api.idp_checks.IdpCheckResponse`
    :   Create a new checks.
        
        Args:
            body: IdpCheckCreateRequest request with required fields.
            scope: Scope containing resource scope. If None, uses client default scope.
            scope: Scope containing org. If None, uses client default scope.
        
        Returns:
            IdpCheckResponse: The created checks.
        
        Raises:
            ScopeNotSetError: If scope cannot be resolved.
            ApiError: For non-2xx responses.

    `delete(self, identifier: str, force_delete: bool | None = False, scope: Scope | None = None) ‑> dict | None`
    :   Delete a checks.
        
        Args:
            identifier: checks identifier.
            force_delete: Whether to force delete the checks.
            scope: Scope containing resource scope. If None, uses client default scope.
        
        Returns:
            dict | None: Response data (typically empty for DELETE).
        
        Raises:
            ScopeNotSetError: If scope cannot be resolved.
            ApiError: For non-2xx responses.

    `get(self, identifier: str, custom_check: bool | None = True, scope: Scope | None = None) ‑> harness_platform_sdk.models.idp_api.idp_checks.IdpCheckResponse`
    :   Get a single checks by ID.
        
        Args:
            identifier: Check identifier.
            custom_check: Whether to retrieve custom checks.
            scope: Scope containing resource scope. If None, uses client default scope.
        
        Returns:
            IdpCheckResponse: The requested checks.
        
        Raises:
            ScopeNotSetError: If scope cannot be resolved.
            ApiError: For non-2xx responses.

    `list(self, scope: Scope | None = None, **kwargs) ‑> Iterator[harness_platform_sdk.models.idp_api.idp_checks.IdpCheckResponse]`
    :   List checkss in the specified organization.
        
        Args:
            scope: Scope containing org. If None, uses client default scope.
            **kwargs: Additional query parameters (e.g., searchTerm).
        
        Yields:
            IdpCheckResponse: Individual checks items across all pages.
        
        Raises:
            ScopeNotSetError: If scope cannot be resolved.

    `update(self, identifier: str, body: IdpCheckCreateRequest, scope: Scope | None = None) ‑> harness_platform_sdk.models.idp_api.idp_checks.IdpCheckResponse`
    :   Update an existing checks.
        
        Args:
            identifier: checks identifier.
            body: IdpCheckCreateRequest request with updated fields.
            scope: Scope containing resource scope. If None, uses client default scope.
        
        Returns:
            IdpCheckResponse: The updated checks.
        
        Raises:
            ScopeNotSetError: If scope cannot be resolved.
            ApiError: For non-2xx responses.