"""ApiKey resource models for Harness SDK.

Defines request/response models for apikey CRUD operations.
"""

from __future__ import annotations

from pydantic import Field

from harness_platform_sdk.base_model import HarnessModel


class ApiKeyResponse(HarnessModel):
    """ApiKey resource response model.

    Used for both get() and list() item responses.
    """

    identifier: str
    name: str
    account_identifier: str = Field(default=None, alias="accountIdentifier")
    org_identifier: str | None = Field(default=None, alias="orgIdentifier")
    project_identifier: str | None = Field(default=None, alias="projectIdentifier")
    description: str | None = None
    tags: dict[str, str] | None = {}
    governance_metadata: dict | None = Field(default={}, alias="governanceMetadata")
    #####
    # Additional Response properties
    #####
    created_at: int = Field(default=None, alias="createdAt")
    updated_at: int = Field(default=None, alias="updatedAt")
    parent_identifier: str = Field(alias="parentIdentifier")
    api_key_type: str = Field(alias="apiKeyType")
    time_to_expire_token: int = Field(alias="defaultTimeToExpireToken")
    tokens_count: int = Field(default=0, alias="tokensCount")


class ApiKeyCreateRequest(HarnessModel):
    """ApiKey creation request model."""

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
    parent_identifier: str = Field(alias="parentIdentifier")
    api_key_type: str = Field(alias="apiKeyType")
