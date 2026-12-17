"""Idplayout resource models for Harness SDK.

Defines request/response models for idplayout CRUD operations.
"""

from __future__ import annotations

from pydantic import Field

from harness_platform_sdk.base_model import HarnessModel


class IdpLayoutResponse(HarnessModel):
    """Idplayout resource response model.

    Used for both get() and list() item responses.
    """

    identifier: str = Field(alias="id")
    name: str
    display_name: str = Field(alias="displayName")
    account_identifier: str = Field(default=None, alias="accountIdentifier")
    org_identifier: str | None = Field(default=None, alias="orgIdentifier")
    project_identifier: str | None = Field(default=None, alias="projectIdentifier")
    description: str | None = None
    tags: dict[str, str] | None = {}
    #####
    # Additional Response properties
    #####
    created_at: str = Field(default=None, alias="created_at")
    updated_at: str = Field(default=None, alias="updated_at")
    created_by: dict | None = {}
    updated_by: dict | None = {}
    entity_kind: str
    entity_type: str
    custom_kind: bool
    layout_type: str
    layout_tabs: list[dict, dict]


class IdpLayoutCreateRequest(HarnessModel):
    """Idplayout creation request model."""

    name: str
    display_name: str
    account_identifier: str = Field(default=None, alias="accountIdentifier")
    org_identifier: str | None = Field(default=None, alias="orgIdentifier")
    project_identifier: str | None = Field(default=None, alias="projectIdentifier")
    description: str | None = None
    tags: dict[str, str] | None = {}
    #####
    # Additional Response properties
    #####
