Module harness_platform_sdk.models.code_api
===========================================
Harness models for /code/api/ resources.

Domain-specific request and response models for CODE classes

Sub-modules
-----------
* harness_platform_sdk.models.code_api.code_pull_requests
* harness_platform_sdk.models.code_api.code_repos
* harness_platform_sdk.models.code_api.code_user_groups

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

`CodeRepoCreateRequest(**data: Any)`
:   CodeRepo creation request model.
    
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

    `default_branch: str`
    :   The type of the None singleton.

    `description: str | None`
    :   The type of the None singleton.

    `git_ignore: str | None`
    :   The type of the None singleton.

    `identifier: str`
    :   The type of the None singleton.

    `is_public: bool | None`
    :   The type of the None singleton.

    `name: str`
    :   The type of the None singleton.

    `org_identifier: str | None`
    :   The type of the None singleton.

    `project_identifier: str | None`
    :   The type of the None singleton.

    `readme: bool | None`
    :   The type of the None singleton.

    `repo_license: str | None`
    :   The type of the None singleton.

    `tags: dict[str, str] | None`
    :   The type of the None singleton.

`CodeRepoResponse(**data: Any)`
:   CodeRepo resource response model.
    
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

    `archived: bool | None`
    :   The type of the None singleton.

    `created_at: int`
    :   The type of the None singleton.

    `created_by: int`
    :   The type of the None singleton.

    `default_branch: str`
    :   The type of the None singleton.

    `description: str | None`
    :   The type of the None singleton.

    `fork_id: int`
    :   The type of the None singleton.

    `git_ssh_url: str`
    :   The type of the None singleton.

    `git_url: str`
    :   The type of the None singleton.

    `identifier: int`
    :   The type of the None singleton.

    `import_failed: bool | None`
    :   The type of the None singleton.

    `importing: bool | None`
    :   The type of the None singleton.

    `is_favorite: bool | None`
    :   The type of the None singleton.

    `is_public: bool | None`
    :   The type of the None singleton.

    `last_git_push: int`
    :   The type of the None singleton.

    `name: str`
    :   The type of the None singleton.

    `num_closed_pulls: int`
    :   The type of the None singleton.

    `num_forks: int`
    :   The type of the None singleton.

    `num_merged_pulls: int`
    :   The type of the None singleton.

    `num_open_pulls: int`
    :   The type of the None singleton.

    `num_pulls: int`
    :   The type of the None singleton.

    `org_identifier: str | None`
    :   The type of the None singleton.

    `path: str`
    :   The type of the None singleton.

    `project_identifier: str | None`
    :   The type of the None singleton.

    `root_space_id: int`
    :   The type of the None singleton.

    `root_space_identifier: str`
    :   The type of the None singleton.

    `size: int`
    :   The type of the None singleton.

    `size_lfs: int`
    :   The type of the None singleton.

    `size_updated: int`
    :   The type of the None singleton.

    `state: int`
    :   The type of the None singleton.

    `tags: dict[str, str] | None`
    :   The type of the None singleton.

    `updated_at: int`
    :   The type of the None singleton.

`CodeUserGroupCreateRequest(**data: Any)`
:   CodeUserGroup creation request model.
    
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

    `identifier: str`
    :   The type of the None singleton.

    `name: str`
    :   The type of the None singleton.

    `org_identifier: str | None`
    :   The type of the None singleton.

    `project_identifier: str | None`
    :   The type of the None singleton.

    `tags: dict[str, str] | None`
    :   The type of the None singleton.

`CodeUserGroupResponse(**data: Any)`
:   CodeUserGroup resource response model.
    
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

    `identifier: str`
    :   The type of the None singleton.

    `name: str`
    :   The type of the None singleton.

    `org_identifier: str | None`
    :   The type of the None singleton.

    `project_identifier: str | None`
    :   The type of the None singleton.

    `tags: dict[str, str] | None`
    :   The type of the None singleton.

    `updated_at: int`
    :   The type of the None singleton.