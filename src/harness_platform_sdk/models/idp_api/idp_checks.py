"""Check resource models for Harness SDK.

Defines request/response models for check CRUD operations.
"""

from __future__ import annotations

from pydantic import Field

from harness_platform_sdk.base_model import HarnessModel


class IdpCheckResponse(HarnessModel):
    """Check resource response model.

    Used for both get() and list() item responses.
    """

    identifier: str
    name: str
    account_identifier: str = Field(default=None, alias="accountIdentifier")
    org_identifier: str | None = Field(default=None, alias="orgIdentifier")
    project_identifier: str | None = Field(default=None, alias="projectIdentifier")
    description: str | None = None
    tags: list[str, str] | None = []
    #####
    # Additional Response properties
    #####


class IdpCheckCreateRequest(IdpCheckResponse):
    """Check creation request model."""

    identifier: str
    name: str
    account_identifier: str = Field(default=None, alias="accountIdentifier")
    org_identifier: str | None = Field(default=None, alias="orgIdentifier")
    project_identifier: str | None = Field(default=None, alias="projectIdentifier")
    description: str | None = None
    tags: list[str, str] | None = []
    #####
    # Additional Response properties
    #####
    custom: bool
    default_behaviour: str
    rule_strategy: str
    rules: list[dict, dict]
