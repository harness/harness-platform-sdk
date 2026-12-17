Module harness_platform_sdk.models.idp_api.scorecards
=====================================================
Scorecard resource models for Harness SDK.

Defines request/response models for scorecard CRUD operations.

Classes
-------

`ScorecardCreateRequest(**data: Any)`
:   Scorecard creation request model.
    
    Create a new model by parsing and validating input data from keyword arguments.
    
    Raises [`ValidationError`][pydantic_core.ValidationError] if the input data cannot be
    validated to form a valid model.
    
    `self` is explicitly positional-only to allow `self` as a field name.

    ### Ancestors (in MRO)

    * harness_platform_sdk.models.idp_api.scorecards.ScorecardResponseBase
    * harness_platform_sdk.base_model.HarnessModel
    * pydantic.main.BaseModel

    ### Class variables

    `on_demand: bool | None`
    :   The type of the None singleton.

    `scorecard_filter: dict`
    :   The type of the None singleton.

    `weightage_strategy: str`
    :   The type of the None singleton.

`ScorecardResponse(**data: Any)`
:   Scorecard resource response model.
    
    Used for both get() and list() item responses.
    
    Create a new model by parsing and validating input data from keyword arguments.
    
    Raises [`ValidationError`][pydantic_core.ValidationError] if the input data cannot be
    validated to form a valid model.
    
    `self` is explicitly positional-only to allow `self` as a field name.

    ### Ancestors (in MRO)

    * harness_platform_sdk.models.idp_api.scorecards.ScorecardResponseBase
    * harness_platform_sdk.base_model.HarnessModel
    * pydantic.main.BaseModel

    ### Class variables

    `components: int | None`
    :   The type of the None singleton.

    `on_demand: bool | None`
    :   The type of the None singleton.

    `scorecard_filter: dict`
    :   The type of the None singleton.

    `weightage_strategy: str`
    :   The type of the None singleton.

`ScorecardResponseBase(**data: Any)`
:   Scorecard resource base response model.
    
    Used for both get() and list() item responses.
    
    Create a new model by parsing and validating input data from keyword arguments.
    
    Raises [`ValidationError`][pydantic_core.ValidationError] if the input data cannot be
    validated to form a valid model.
    
    `self` is explicitly positional-only to allow `self` as a field name.

    ### Ancestors (in MRO)

    * harness_platform_sdk.base_model.HarnessModel
    * pydantic.main.BaseModel

    ### Descendants

    * harness_platform_sdk.models.idp_api.scorecards.ScorecardCreateRequest
    * harness_platform_sdk.models.idp_api.scorecards.ScorecardResponse

    ### Class variables

    `account_identifier: str`
    :   The type of the None singleton.

    `created_at: int`
    :   The type of the None singleton.

    `description: str | None`
    :   The type of the None singleton.

    `identifier: str`
    :   The type of the None singleton.

    `name: str`
    :   The type of the None singleton.

    `org_identifier: str | None`
    :   The type of the None singleton.

    `percentage: int | None`
    :   The type of the None singleton.

    `project_identifier: str | None`
    :   The type of the None singleton.

    `published: bool | None`
    :   The type of the None singleton.

    `scorecard_checks: list[dict, dict]`
    :   The type of the None singleton.

    `tags: dict[str, str] | None`
    :   The type of the None singleton.

    `updated_at: int`
    :   The type of the None singleton.