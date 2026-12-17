"""Scorecard resource models for Harness SDK.

Defines request/response models for scorecard CRUD operations.
"""

from __future__ import annotations

from pydantic import Field

from harness_platform_sdk.base_model import HarnessModel


class ScorecardResponseBase(HarnessModel):
    """Scorecard resource base response model.

    Used for both get() and list() item responses.
    """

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
    created_at: int = Field(default=None, alias="createdAt")
    updated_at: int = Field(default=None, alias="updatedAt")
    scorecard_checks: list[dict, dict]
    published: bool | None = False
    percentage: int | None = 0


class ScorecardResponse(ScorecardResponseBase):
    """Scorecard resource response model.

    Used for both get() and list() item responses.
    """

    scorecard_filter: dict
    weightage_strategy: str
    on_demand: bool | None = False
    components: int | None = 0


class ScorecardCreateRequest(ScorecardResponseBase):
    """Scorecard creation request model."""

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
    scorecard_filter: dict
    weightage_strategy: str
    on_demand: bool | None = False
