Module harness_platform_sdk.code_api.code_user_groups
=====================================================
CodeUserGroups API client for Harness SDK.

Provides CRUD operations for codeusergroups resources.

Classes
-------

`CodeUserGroupApi(client: HarnessClient)`
:   API client for codeusergroups operations.
    
    Initialize CodeUserGroupsApi with HarnessClient.
    
    Args:
        client: HarnessClient instance for making requests.

    ### Instance variables

    `default_params`
    :   Get the Default Request Parameters configuration.

    `resolved_scope`
    :   Get the Resolved Scope configuration.

    `root_api_path: str`
    :   Root API path for code user groups.

    `should_wrap: bool`
    :   Whether to wrap request bodies.

    `unwrap_key: str`
    :   Unwrap key for response data.

    `wrap_key: str`
    :   Wrap key for request bodies.

    ### Methods

    `get(self, identifier: str, scope: Scope | None = None) ‑> harness_platform_sdk.models.code_api.code_user_groups.CodeUserGroupResponse`
    :   Get a single codeusergroups by ID.
        
        Args:
            identifier: CodeUserGroup identifier.
            scope: Scope containing resource scope. If None, uses client default scope.
        
        Returns:
            CodeUserGroupResponse: The requested codeusergroups.
        
        Raises:
            ScopeNotSetError: If scope cannot be resolved.
            ApiError: For non-2xx responses.

    `list(self, scope: Scope | None = None, **kwargs) ‑> Iterator[harness_platform_sdk.models.code_api.code_user_groups.CodeUserGroupResponse]`
    :   List codeusergroupss in the specified organization.
        
        Args:
            scope: Scope containing org. If None, uses client default scope.
            **kwargs: Additional query parameters (e.g., searchTerm).
        
        Yields:
            CodeUserGroupResponse: Individual codeusergroups items across all pages.
        
        Raises:
            ScopeNotSetError: If scope cannot be resolved.