"""Codepullrequest resource models for Harness SDK.

Defines request/response models for codepullrequest CRUD operations.
"""

from __future__ import annotations

from pydantic import Field

from harness_platform_sdk.base_model import HarnessModel


class CodePullRequestResponse(HarnessModel):
    """CodePullRequest resource response model.

    Used for both get() and list() item responses.
    """

    identifier: int = Field(alias="number")
    name: str = Field(alias="title")
    account_identifier: str = Field(default=None, alias="accountIdentifier")
    org_identifier: str | None = Field(default=None, alias="orgIdentifier")
    project_identifier: str | None = Field(default=None, alias="projectIdentifier")
    repository_identifier: str
    description: str | None = None
    tags: dict[str, str] | None = {}
    #####
    # Additional Response properties
    #####
    repository_identifier: str
    created_at: int = Field(default=None, alias="createdAt")
    updated_at: int = Field(default=None, alias="updatedAt")
    pull_request_url: str | None = None


class CodePullRequestCreateRequest(HarnessModel):
    """CodePullRequest creation request model."""

    identifier: int | None = 1
    title: str = Field(alias="name")
    account_identifier: str = Field(default=None, alias="accountIdentifier")
    org_identifier: str | None = Field(default=None, alias="orgIdentifier")
    project_identifier: str | None = Field(default=None, alias="projectIdentifier")
    description: str | None = None
    tags: dict[str, str] | None = {}
    #####
    # Additional Response properties
    #####
    repository_identifier: str
    source_branch: str
    source_repo_ref: str | None = None
    target_branch: str
    title: str
    state: str | None = None
    is_draft: bool | None = False
    bypass_rules: bool | None = False
    reviewer_ids: list[int] | None = []
    user_group_reviewer_ids: list[int] | None = []
    labels: list[dict[str, str]] | None = []
