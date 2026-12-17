"""CodeRepo resource models for Harness SDK.

Defines request/response models for coderepos CRUD operations.
"""

from __future__ import annotations

from pydantic import Field

from harness_platform_sdk.base_model import HarnessModel


class CodeRepoResponse(HarnessModel):
    """CodeRepo resource response model.

    Used for both get() and list() item responses.
    """

    identifier: int = Field(default=None, alias="id")
    name: str = Field(default=None, alias="identifier")
    account_identifier: str = Field(default=None, alias="accountIdentifier")
    org_identifier: str | None = Field(default=None, alias="orgIdentifier")
    project_identifier: str | None = Field(default=None, alias="projectIdentifier")
    description: str | None = None
    tags: dict[str, str] | None = {}
    #####
    # Additional Response properties
    #####
    created_by: int
    created_at: int = Field(default=None, alias="created")
    updated_at: int = Field(default=None, alias="updated")
    last_git_push: int
    size_updated: int
    state: int

    path: str
    root_space_id: int
    root_space_identifier: str
    default_branch: str
    git_ssh_url: str
    git_url: str
    fork_id: int

    archived: bool | None = False
    import_failed: bool | None = False
    importing: bool | None = False
    is_favorite: bool | None = False
    is_public: bool | None = False

    num_closed_pulls: int
    num_forks: int
    num_merged_pulls: int
    num_open_pulls: int
    num_pulls: int
    size: int
    size_lfs: int


class CodeRepoCreateRequest(HarnessModel):
    """CodeRepo creation request model."""

    identifier: str
    name: str
    account_identifier: str = Field(default=None, alias="accountIdentifier")
    org_identifier: str | None = Field(default=None, alias="orgIdentifier")
    project_identifier: str | None = Field(default=None, alias="projectIdentifier")
    description: str | None = None
    tags: dict[str, str] | None = {}
    #####
    # Additional Response properties
    #####
    default_branch: str
    git_ignore: str | None = None
    repo_license: str | None = None
    is_public: bool | None = False
    readme: bool | None = False
