Module harness_platform_sdk.models.code_api.code_pull_requests
==============================================================
Codepullrequest resource models for Harness SDK.

Defines request/response models for codepullrequest CRUD operations.

Classes
-------

`CodePullRequestCreateRequest(**data: Any)`
:   CodePullRequest creation request model.
    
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

    `bypass_rules: bool | None`
    :   The type of the None singleton.

    `description: str | None`
    :   The type of the None singleton.

    `identifier: int | None`
    :   The type of the None singleton.

    `is_draft: bool | None`
    :   The type of the None singleton.

    `labels: list[dict[str, str]] | None`
    :   The type of the None singleton.

    `org_identifier: str | None`
    :   The type of the None singleton.

    `project_identifier: str | None`
    :   The type of the None singleton.

    `repository_identifier: str`
    :   The type of the None singleton.

    `reviewer_ids: list[int] | None`
    :   The type of the None singleton.

    `source_branch: str`
    :   The type of the None singleton.

    `source_repo_ref: str | None`
    :   The type of the None singleton.

    `state: str | None`
    :   The type of the None singleton.

    `tags: dict[str, str] | None`
    :   The type of the None singleton.

    `target_branch: str`
    :   The type of the None singleton.

    `title: str`
    :   The type of the None singleton.

    `user_group_reviewer_ids: list[int] | None`
    :   The type of the None singleton.

`CodePullRequestResponse(**data: Any)`
:   CodePullRequest resource response model.
    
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

    `created_at: int`
    :   The type of the None singleton.

    `description: str | None`
    :   The type of the None singleton.

    `identifier: int`
    :   The type of the None singleton.

    `name: str`
    :   The type of the None singleton.

    `org_identifier: str | None`
    :   The type of the None singleton.

    `project_identifier: str | None`
    :   The type of the None singleton.

    `pull_request_url: str | None`
    :   The type of the None singleton.

    `repository_identifier: str`
    :   The type of the None singleton.

    `tags: dict[str, str] | None`
    :   The type of the None singleton.

    `updated_at: int`
    :   The type of the None singleton.