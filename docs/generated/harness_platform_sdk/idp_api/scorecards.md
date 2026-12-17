Module harness_platform_sdk.idp_api.scorecards
==============================================
Scorecards API client for Harness SDK.

Provides CRUD operations for scorecards resources.

Classes
-------

`ScorecardApi(client: HarnessClient)`
:   API client for scorecards operations.
    
    Initialize ScorecardApi with HarnessClient.
    
    Args:
        client: HarnessClient instance for making requests.

    ### Instance variables

    `default_params`
    :   Get the Default Request Parameters configuration.

    `resolved_scope`
    :   Get the Resolved Scope configuration.

    `root_api_path: str`
    :   Return the root API path for scorecards.

    `should_wrap: bool`
    :   Return whether response should be wrapped.

    `unwrap_key: str`
    :   Return the unwrap key for the response.

    `wrap_key: str`
    :   Return the wrap key for the response.

    ### Methods

    `create(self, body: ScorecardCreateRequest, scope: Scope | None = None) ‑> harness_platform_sdk.models.idp_api.scorecards.ScorecardResponse`
    :   Create a new scorecards.
        
        Args:
            body: ScorecardCreateRequest request with required fields.
            scope: Scope containing resource scope. If None, uses client default scope.
            scope: Scope containing org. If None, uses client default scope.
        
        Returns:
            ScorecardResponse: The created scorecards.
        
        Raises:
            ScopeNotSetError: If scope cannot be resolved.
            ApiError: For non-2xx responses.

    `delete(self, identifier: str, scope: Scope | None = None) ‑> dict | None`
    :   Delete a scorecards.
        
        Args:
            identifier: scorecards identifier.
            scope: Scope containing resource scope. If None, uses client default scope.
        
        Returns:
            dict | None: Response data (typically empty for DELETE).
        
        Raises:
            ScopeNotSetError: If scope cannot be resolved.
            ApiError: For non-2xx responses.

    `get(self, identifier: str, scope: Scope | None = None) ‑> harness_platform_sdk.models.idp_api.scorecards.ScorecardResponse`
    :   Get a single scorecards by ID.
        
        Args:
            identifier: Scorecard identifier.
            scope: Scope containing resource scope. If None, uses client default scope.
        
        Returns:
            ScorecardResponse: The requested scorecards.
        
        Raises:
            ScopeNotSetError: If scope cannot be resolved.
            ApiError: For non-2xx responses.

    `list(self, scope: Scope | None = None, **kwargs) ‑> Iterator[harness_platform_sdk.models.idp_api.scorecards.ScorecardResponse]`
    :   List scorecardss in the specified organization.
        
        Args:
            scope: Scope containing org. If None, uses client default scope.
            **kwargs: Additional query parameters (e.g., searchTerm).
        
        Yields:
            ScorecardResponse: Individual scorecards items across all pages.
        
        Raises:
            ScopeNotSetError: If scope cannot be resolved.

    `update(self, identifier: str, body: ScorecardCreateRequest, scope: Scope | None = None) ‑> harness_platform_sdk.models.idp_api.scorecards.ScorecardResponse`
    :   Update an existing scorecards.
        
        Args:
            identifier: scorecards identifier.
            body: ScorecardCreateRequest request with updated fields.
            scope: Scope containing resource scope. If None, uses client default scope.
        
        Returns:
            ScorecardResponse: The updated scorecards.
        
        Raises:
            ScopeNotSetError: If scope cannot be resolved.
            ApiError: For non-2xx responses.