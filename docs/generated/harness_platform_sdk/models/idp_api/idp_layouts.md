Module harness_platform_sdk.models.idp_api.idp_layouts
======================================================
Idplayout resource models for Harness SDK.

Defines request/response models for idplayout CRUD operations.

Classes
-------

`IdpLayoutCreateRequest(**data: Any)`
:   Idplayout creation request model.
    
    Create a new model by parsing and validating input data from keyword arguments.
    
    Raises [`ValidationError`][pydantic_core.ValidationError] if the input data cannot be
    validated to form a valid model.
    
    `self` is explicitly positional-only to allow `self` as a field name.

    ### Ancestors (in MRO)

    * harness_platform_sdk.base_model.HarnessModel
    * pydantic.main.BaseModel

    ### Class variables

    `account_identifier: str`
    :   The type of the None singleton.

    `description: str | None`
    :   The type of the None singleton.

    `display_name: str`
    :   The type of the None singleton.

    `name: str`
    :   The type of the None singleton.

    `org_identifier: str | None`
    :   The type of the None singleton.

    `project_identifier: str | None`
    :   The type of the None singleton.

    `tags: dict[str, str] | None`
    :   The type of the None singleton.

`IdpLayoutResponse(**data: Any)`
:   Idplayout resource response model.
    
    Used for both get() and list() item responses.
    
    Create a new model by parsing and validating input data from keyword arguments.
    
    Raises [`ValidationError`][pydantic_core.ValidationError] if the input data cannot be
    validated to form a valid model.
    
    `self` is explicitly positional-only to allow `self` as a field name.

    ### Ancestors (in MRO)

    * harness_platform_sdk.base_model.HarnessModel
    * pydantic.main.BaseModel

    ### Class variables

    `account_identifier: str`
    :   The type of the None singleton.

    `created_at: str`
    :   The type of the None singleton.

    `created_by: dict | None`
    :   The type of the None singleton.

    `custom_kind: bool`
    :   The type of the None singleton.

    `description: str | None`
    :   The type of the None singleton.

    `display_name: str`
    :   The type of the None singleton.

    `entity_kind: str`
    :   The type of the None singleton.

    `entity_type: str`
    :   The type of the None singleton.

    `identifier: str`
    :   The type of the None singleton.

    `layout_tabs: list[dict, dict]`
    :   The type of the None singleton.

    `layout_type: str`
    :   The type of the None singleton.

    `name: str`
    :   The type of the None singleton.

    `org_identifier: str | None`
    :   The type of the None singleton.

    `project_identifier: str | None`
    :   The type of the None singleton.

    `tags: dict[str, str] | None`
    :   The type of the None singleton.

    `updated_at: str`
    :   The type of the None singleton.

    `updated_by: dict | None`
    :   The type of the None singleton.