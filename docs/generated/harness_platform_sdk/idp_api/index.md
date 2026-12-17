Module harness_platform_sdk.idp_api
===================================
Internal Developer Portal (IDP) API resources.

Provides APIs for managing catalog entities, scores, and custom properties
under the /idp/ path root.

Sub-modules
-----------
* harness_platform_sdk.idp_api.catalog_custom_properties
* harness_platform_sdk.idp_api.entities
* harness_platform_sdk.idp_api.idp_checks
* harness_platform_sdk.idp_api.idp_layouts
* harness_platform_sdk.idp_api.scorecards
* harness_platform_sdk.idp_api.scores

Classes
-------

`CatalogCustomPropertyApi(client: HarnessClient)`
:   API client for catalog_custom_properties operations.
    
    Initialize CatalogCustomPropertyApi with HarnessClient.
    
    Args:
        client: HarnessClient instance for making requests.

    ### Instance variables

    `default_params`
    :   Get the Default Request Parameters configuration.

    `resolved_scope`
    :   Get the Resolved Scope configuration.

    `root_api_path: str`
    :   Get the root API path for catalog custom property endpoints.
        
        Returns:
            str: The base API path for catalog custom property operations.

    `should_wrap: bool`
    :   Check if request bodies should be wrapped.
        
        Returns:
            bool: True if request bodies need to be wrapped before sending to API.

    `unwrap_key: str`
    :   Get the response unwrap key for catalog custom property data.
        
        Returns:
            str: The key used to extract catalog custom property data from API responses, or None if not needed.

    `wrap_key: str`
    :   Get the wrap key for catalog custom property request bodies.
        
        Returns:
            str: The key used to wrap catalog custom property data in API requests, or None if not used.

    ### Methods

    `create(self, body: CatalogCustomPropertyCreateRequest, dry_run: bool | None = False, scope: Scope | None = None) ‑> harness_platform_sdk.models.idp_api.catalog_custom_properties.CatalogCustomPropertyResponse`
    :   Create a new catalog custom property for an entity.
        
        Args:
            body: CatalogCustomPropertyCreateRequest with required fields.
            dry_run: If True, perform a dry run without persisting changes.
            scope: Scope containing resource scope. If None, uses client default scope.
        
        Returns:
            CatalogCustomPropertyResponse: The created property (returns input body).
        
        Raises:
            ScopeNotSetError: If scope cannot be resolved.
            ApiError: For non-2xx responses.

    `delete(self, body: CatalogCustomPropertyCreateRequest, dry_run: bool | None = False, scope: Scope | None = None) ‑> dict | None`
    :   Delete a catalog custom property from an entity.
        
        Args:
            body: CatalogCustomPropertyCreateRequest with entity/property identifiers.
            dry_run: If True, perform a dry run without persisting changes.
            scope: Scope containing resource scope. If None, uses client default scope.
        
        Returns:
            dict | None: Response data (typically empty for DELETE).
        
        Raises:
            ScopeNotSetError: If scope cannot be resolved.
            ApiError: For non-2xx responses.

    `generate_entity_ref(self, identifier: str, kind: str, **kwargs)`
    :   Generate a fully qualified entity reference in format 'kind:scope/identifier'.

    `get_by_entity(self, identifier: str, kind: str, scope: Scope | None = None, **kwargs) ‑> harness_platform_sdk.models.idp_api.catalog_custom_properties.CatalogCustomPropertyResponseByEntity`
    :   Get entities by custom_property in the specified organization.
        
        Args:
            identifier: Property identifier.
            kind: Entity kind.
            scope: Scope containing org. If None, uses client default scope.
            **kwargs: Additional query parameters (e.g., searchTerm).
        
        Yields:
            CatalogCustomPropertyResponse: Individual catalog_custom_properties items across all pages.
        
        Raises:
            ScopeNotSetError: If scope cannot be resolved.

    `get_by_property(self, catalog_property: str, scope: Scope | None = None, **kwargs) ‑> Iterator[harness_platform_sdk.models.idp_api.catalog_custom_properties.CatalogCustomPropertyResponse]`
    :   Get entities by custom_property in the specified organization.
        
        Args:
            catalog_property: String representation of the property to filter entities by.
            scope: Scope containing org. If None, uses client default scope.
            **kwargs: Additional query parameters (e.g., searchTerm).
        
        Yields:
            CatalogCustomPropertyResponse: Individual catalog_custom_properties items across all pages.
        
        Raises:
            ScopeNotSetError: If scope cannot be resolved.

    `update(self, body: CatalogCustomPropertyCreateRequest, dry_run: bool | None = False, scope: Scope | None = None) ‑> harness_platform_sdk.models.idp_api.catalog_custom_properties.CatalogCustomPropertyResponse`
    :   Update an existing catalog_custom_properties.
        
        Args:
            body: CatalogCustomPropertyCreateRequest request with updated fields.
            dry_run: If True, perform a dry run without persisting changes.
            scope: Scope containing resource scope. If None, uses client default scope.
        
        Returns:
            CatalogCustomPropertyResponse: The updated catalog_custom_properties.
        
        Raises:
            ScopeNotSetError: If scope cannot be resolved.
            ApiError: For non-2xx responses.

`EntityApi(client: HarnessClient)`
:   API client for entity operations.
    
    Initialize EntityApi with HarnessClient.
    
    Args:
        client: HarnessClient instance for making requests.

    ### Instance variables

    `default_params`
    :   Get the Default Request Parameters configuration.

    `resolved_scope`
    :   Get the Resolved Scope configuration.

    `root_api_path: str`
    :   Get the root API path for entity endpoints.
        
        Returns:
            str: The base API path for entity operations.

    `should_wrap: bool`
    :   Check if request bodies should be wrapped.
        
        Returns:
            bool: True if request bodies need to be wrapped before sending to API.

    `unwrap_key: str`
    :   Get the response unwrap key for entity data.
        
        Returns:
            str: The key used to extract entity data from API responses, or None if not needed.

    `wrap_key: str`
    :   Get the wrap key for entity request bodies.
        
        Returns:
            str: The key used to wrap entity data in API requests, or None if not used.

    ### Methods

    `create(self, body: EntityCreateRequest, scope: Scope | None = None) ‑> harness_platform_sdk.models.idp_api.entities.EntityResponse`
    :   Create a new entity.
        
        Args:
            body: EntityCreateRequest with required fields.
            scope: Scope containing resource scope. If None, uses client default scope.
        
        Returns:
            EntityResponse: The created entity.
        
        Raises:
            ScopeNotSetError: If scope cannot be resolved.
            ApiError: For non-2xx responses.

    `delete(self, identifier: str, kind: str, scope: Scope | None = None) ‑> dict | None`
    :   Delete an entity.
        
        Args:
            identifier: Entity identifier.
            kind: Entity kind.
            scope: Scope containing resource scope. If None, uses client default scope.
        
        Returns:
            dict | None: Response data (typically empty for DELETE).
        
        Raises:
            ScopeNotSetError: If scope cannot be resolved.
            ApiError: For non-2xx responses.

    `get(self, identifier: str, kind: str, scope: Scope | None = None) ‑> harness_platform_sdk.models.idp_api.entities.EntityResponse`
    :   Get a single entity by ID and kind.
        
        Args:
            identifier: Entity identifier.
            kind: Entity kind.
            scope: Scope containing resource scope. If None, uses client default scope.
        
        Returns:
            EntityResponse: The requested entity.
        
        Raises:
            ScopeNotSetError: If scope cannot be resolved.
            ApiError: For non-2xx responses.

    `list(self, scope: Scope | None = None, recursive=False, **kwargs) ‑> Iterator[harness_platform_sdk.models.idp_api.entities.EntityResponse]`
    :   List entities in the specified organization.
        
        Args:
            scope: Scope containing org. If None, uses client default scope.
            recursive: If True, recursively list entities.
            **kwargs: Additional query parameters (e.g., searchTerm).
        
        Yields:
            EntityResponse: Individual entity items across all pages.
        
        Raises:
            ScopeNotSetError: If scope cannot be resolved.

    `update(self, identifier: str, kind: str, body: EntityCreateRequest, scope: Scope | None = None) ‑> harness_platform_sdk.models.idp_api.entities.EntityResponse`
    :   Update an existing entity.
        
        Args:
            identifier: Entity identifier.
            kind: Entity kind.
            body: EntityCreateRequest with updated fields.
            scope: Scope containing resource scope. If None, uses client default scope.
        
        Returns:
            EntityResponse: The updated entity.
        
        Raises:
            ScopeNotSetError: If scope cannot be resolved.
            ApiError: For non-2xx responses.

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

`ScoreApi(client: HarnessClient)`
:   API client for scores operations.
    
    Initialize ScoreApi with HarnessClient.
    
    Args:
        client: HarnessClient instance for making requests.

    ### Instance variables

    `default_params`
    :   Get the Default Request Parameters configuration.

    `resolved_scope`
    :   Get the Resolved Scope configuration.

    `root_api_path: str`
    :   Get the root API path for score endpoints.
        
        Returns:
            str: The base API path for score operations.

    `should_wrap: bool`
    :   Check if request bodies should be wrapped.
        
        Returns:
            bool: True if request bodies need to be wrapped before sending to API.

    `unwrap_key: str`
    :   Get the response unwrap key for score data.
        
        Returns:
            str: The key used to extract score data from API responses, or None if not needed.

    `wrap_key: str`
    :   Get the wrap key for score request bodies.
        
        Returns:
            str: The key used to wrap score data in API requests, or None if not used.

    ### Methods

    `get(self, identifier: str, kind: str, scope: Scope | None = None, **kwargs) ‑> Iterator[harness_platform_sdk.models.idp_api.scores.ScoreResponse]`
    :   Get a single scores by Entity Identifier and Kind.
        
        Args:
            identifier: Entity identifier.
            kind: Entity kind.
            scope: Entity Scope . If None, uses client default scope.
            **kwargs: Additional query parameters.
        
        Yields:
            ScoreResponse: The requested scores.
        
        Raises:
            ScopeNotSetError: If scope cannot be resolved.

    `get_summary(self, identifier: str, kind: str, scope: Scope | None = None) ‑> harness_platform_sdk.models.idp_api.scores.ScoreSummaryResponse`
    :   Get a summary of scores by Entity Identifier and Kind.
        
        Args:
            identifier: Entity identifier.
            kind: Entity kind.
            scope: Entity Scope . If None, uses client default scope.
        
        Returns:
            ScoreResponse: The requested scores.
        
        Raises:
            ScopeNotSetError: If scope cannot be resolved.
            ApiError: For non-2xx responses.

    `list(self, kind: str, entity_type: str | None = None, owners: list[str] | None = None, tags: list[str] | None = None, lifecycle: list[str] | None = None, scope: Scope | None = None) ‑> harness_platform_sdk.models.idp_api.scores.ScoreResponse`
    :   List scores by kind and filters.
        
        Args:
            kind: Entity kind.
            entity_type: Entity entity_type.
            owners: List of Entity owners.
            tags: List of Entity tags.
            lifecycle: List of Entity lifecycle.
            scope: Entity Scope . If None, uses client default scope.
        
        Yields:
            ScoreResponse: Individual scores items across all pages.
        
        Raises:
            ScopeNotSetError: If scope cannot be resolved.
            ApiError: For non-2xx responses.

    `recalibrate(self, identifier: str, kind: str, scorecard_identifier: str, scope: Scope | None = None) ‑> harness_platform_sdk.models.idp_api.scores.ScoreSummaryResponse`
    :   Recalibrate the score for a scorecard on an entity.
        
        Triggers a recalculation of the specified scorecard against the entity.
        
        Args:
            identifier: Entity identifier.
            kind: Entity kind.
            scorecard_identifier: Scorecard identifier to recalibrate.
            scope: Entity scope. If None, uses client default scope.
        
        Returns:
            ScoreSummaryResponse: Updated scorecard summary after recalibration.
        
        Raises:
            ScopeNotSetError: If scope cannot be resolved.
            ApiError: For non-2xx responses.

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