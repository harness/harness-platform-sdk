Module harness_platform_sdk.idp_api.idp_layouts
===============================================
Idplayouts API client for Harness SDK.

Provides CRUD operations for idp_layouts resources.

Classes
-------

`IdpLayoutApi(client: HarnessClient)`
:   API client for idp_layouts operations.
    
    Initialize IdpLayoutApi with HarnessClient.
    
    Args:
        client: HarnessClient instance for making requests.

    ### Instance variables

    `default_params`
    :   Get the Default Request Parameters configuration.

    `resolved_scope`
    :   Get the Resolved Scope configuration.

    `root_api_path: str`
    :   Return the root API path for idp_layouts.

    `should_wrap: bool`
    :   Return whether response should be wrapped.

    `unwrap_key: str`
    :   Return the unwrap key for the response.

    `wrap_key: str`
    :   Return the wrap key for the response.

    ### Methods

    `create(self, body: IdpLayoutCreateRequest, scope: Scope | None = None) ‑> harness_platform_sdk.models.idp_api.idp_layouts.IdpLayoutResponse`
    :   Create a new idp_layouts.
        
        Args:
            body: IdpLayoutCreateRequest request with required fields.
            scope: Scope containing resource scope. If None, uses client default scope.
            scope: Scope containing org. If None, uses client default scope.
        
        Returns:
            IdpLayoutResponse: The created idp_layouts.
        
        Raises:
            ScopeNotSetError: If scope cannot be resolved.
            ApiError: For non-2xx responses.

    `delete(self, body: IdpLayoutCreateRequest, scope: Scope | None = None) ‑> dict | None`
    :   Delete a idp_layouts.
        
        Args:
            body: IdpLayoutCreateRequest request with updated fields.
            scope: Scope containing resource scope. If None, uses client default scope.
        
        Returns:
            dict | None: Response data (typically empty for DELETE).
        
        Raises:
            ScopeNotSetError: If scope cannot be resolved.
            ApiError: For non-2xx responses.

    `get(self, identifier: str, scope: Scope | None = None) ‑> harness_platform_sdk.models.idp_api.idp_layouts.IdpLayoutResponse`
    :   Get a single idp_layouts by ID.
        
        Args:
            identifier: Idplayout identifier.
            scope: Scope containing resource scope. If None, uses client default scope.
        
        Returns:
            IdpLayoutResponse: The requested idp_layouts.
        
        Raises:
            ScopeNotSetError: If scope cannot be resolved.
            ApiError: For non-2xx responses.

    `list(self, scope: Scope | None = None, **kwargs) ‑> Iterator[harness_platform_sdk.models.idp_api.idp_layouts.IdpLayoutResponse]`
    :   List idp_layoutss in the specified organization.
        
        Args:
            scope: Scope containing org. If None, uses client default scope.
            **kwargs: Additional query parameters (e.g., searchTerm).
        
        Yields:
            IdpLayoutResponse: Individual idp_layouts items across all pages.
        
        Raises:
            ScopeNotSetError: If scope cannot be resolved.

    `update(self, body: IdpLayoutCreateRequest, scope: Scope | None = None) ‑> harness_platform_sdk.models.idp_api.idp_layouts.IdpLayoutResponse`
    :   Update an existing idp_layouts.
        
        Args:
            body: IdpLayoutCreateRequest request with updated fields.
            scope: Scope containing resource scope. If None, uses client default scope.
        
        Returns:
            IdpLayoutResponse: The updated idp_layouts.
        
        Raises:
            ScopeNotSetError: If scope cannot be resolved.
            ApiError: For non-2xx responses.