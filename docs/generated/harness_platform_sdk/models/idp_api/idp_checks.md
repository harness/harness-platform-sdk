Module harness_platform_sdk.models.idp_api.idp_checks
=====================================================
Check resource models for Harness SDK.

Defines request/response models for check CRUD operations.

Classes
-------

`IdpCheckCreateRequest(**data: Any)`
:   Check creation request model.
    
    Create a new model by parsing and validating input data from keyword arguments.
    
    Raises [`ValidationError`][pydantic_core.ValidationError] if the input data cannot be
    validated to form a valid model.
    
    `self` is explicitly positional-only to allow `self` as a field name.

    ### Ancestors (in MRO)

    * harness_platform_sdk.models.idp_api.idp_checks.IdpCheckResponse
    * harness_platform_sdk.base_model.HarnessModel
    * pydantic.main.BaseModel

    ### Class variables

    `custom: bool`
    :   The type of the None singleton.

    `default_behaviour: str`
    :   The type of the None singleton.

    `rule_strategy: str`
    :   The type of the None singleton.

    `rules: list[dict, dict]`
    :   The type of the None singleton.

`IdpCheckResponse(**data: Any)`
:   Check resource response model.
    
    Used for both get() and list() item responses.
    
    Create a new model by parsing and validating input data from keyword arguments.
    
    Raises [`ValidationError`][pydantic_core.ValidationError] if the input data cannot be
    validated to form a valid model.
    
    `self` is explicitly positional-only to allow `self` as a field name.

    ### Ancestors (in MRO)

    * harness_platform_sdk.base_model.HarnessModel
    * pydantic.main.BaseModel

    ### Descendants

    * harness_platform_sdk.models.idp_api.idp_checks.IdpCheckCreateRequest

    ### Class variables

    `account_identifier: str`
    :   The type of the None singleton.

    `description: str | None`
    :   The type of the None singleton.

    `identifier: str`
    :   The type of the None singleton.

    `name: str`
    :   The type of the None singleton.

    `org_identifier: str | None`
    :   The type of the None singleton.

    `project_identifier: str | None`
    :   The type of the None singleton.

    `tags: list[str, str] | None`
    :   The type of the None singleton.