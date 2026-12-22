"""ApiToken resource models for Harness SDK.

Defines request/response models for apitoken CRUD operations.
"""

from __future__ import annotations

from pydantic import Field

from harness_platform_sdk.base_model import HarnessModel


class PgpIdentity(HarnessModel):
    """PGP key identity (name and email)."""

    name: str | None = None
    email: str | None = None


class ScopedResourcePermission(HarnessModel):
    """Permissions granted on specific resources within a scope."""

    org_identifier: str | None = Field(default=None, alias="orgIdentifier")
    project_identifier: str | None = Field(default=None, alias="projectIdentifier")
    resource_type: str | None = Field(default=None, alias="resourceType")
    resource_identifiers: list[str] | None = Field(default=None, alias="resourceIdentifiers")
    permissions: list[str] | None = None


class ScopedResourceMetadata(HarnessModel):
    """Metadata describing the parent of a scoped resource."""

    parent_resource_id: str | None = Field(default=None, alias="parentResourceId")
    created_by: str | None = Field(default=None, alias="createdBy")


class ApiTokenBaseModel(HarnessModel):
    """ApiToken resource response model.

    Base model used for all payloads.

    """

    identifier: str
    name: str
    account_identifier: str | None = Field(default=None, alias="accountIdentifier")
    org_identifier: str | None = Field(default=None, alias="orgIdentifier")
    project_identifier: str | None = Field(default=None, alias="projectIdentifier")
    parent_identifier: str | None = Field(default=None, alias="parentIdentifier")
    parent_unique_id: str | None = Field(default=None, alias="parentUniqueId")
    api_key_identifier: str | None = Field(default=None, alias="apiKeyIdentifier")
    api_key_type: str | None = Field(default=None, alias="apiKeyType")
    description: str | None = None
    tags: dict[str, str] | None = Field(default_factory=dict)
    #####
    # Token state / validity
    #####
    token: str | None = None
    content: str | None = None
    content: str | None = None
    disabled: bool | None = None
    valid: bool | None = None
    valid_from: int | None = Field(default=None, alias="validFrom")
    valid_to: int | None = Field(default=None, alias="validTo")
    scheduled_expire_time: int | None = Field(default=None, alias="scheduledExpireTime")
    revocation_reason: str | None = Field(default=None, alias="revocationReason")
    token_mode: str | None = Field(default=None, alias="tokenMode")


class ApiTokenResponse(ApiTokenBaseModel):
    """ApiToken resource response model.

    Used for both get() and list() item responses.

    """

    #####
    # User-related properties
    #####
    email: str | None = None
    username: str | None = None
    encoded_password: str | None = Field(default=None, alias="encodedPassword")
    #####
    # Scoped resource properties
    #####
    scoped_resource_metadata: ScopedResourceMetadata | None = Field(
        default=None, alias="scopedResourceMetadata"
    )
    scoped_resource_permissions: list[ScopedResourcePermission] | None = Field(
        default=None, alias="scopedResourcePermissions"
    )
    #####
    # PGP key properties
    #####
    pgp_identities: list[PgpIdentity] | None = Field(default=None, alias="pgpIdentities")
    pgp_is_sub_key: bool | None = Field(default=None, alias="pgpIsSubKey")
    pgp_key_algorithm: str | None = Field(default=None, alias="pgpKeyAlgorithm")
    pgp_key_fingerprint: str | None = Field(default=None, alias="pgpKeyFingerprint")
    pgp_key_id: str | None = Field(default=None, alias="pgpKeyId")
    pgp_key_usage: list[str] | None = Field(default=None, alias="pgpKeyUsage")
    pgp_parent_key_id: str | None = Field(default=None, alias="pgpParentKeyId")
    pgp_primary_identity: PgpIdentity | None = Field(default=None, alias="pgpPrimaryIdentity")
    pgp_primary_user_id: str | None = Field(default=None, alias="pgpPrimaryUserId")
    #####
    # SSH key properties
    #####
    ssh_key_content: str | None = Field(default=None, alias="sshKeyContent")
    ssh_key_fingerprint: str | None = Field(default=None, alias="sshKeyFingerprint")
    ssh_key_usage: list[str] | None = Field(default=None, alias="sshKeyUsage")
    #####
    # Additional Response properties
    #####
    created_at: int | None = Field(default=None, alias="createdAt")
    updated_at: int | None = Field(default=None, alias="updatedAt")


class ApiTokenCreateBaseRequest(ApiTokenBaseModel):
    """ApiToken base creation request model."""

    #####
    # Token state / validity
    #####
    content: str | None = None
    valid: bool | None = None
    valid_from: int = Field(alias="validFrom")
    valid_to: int = Field(alias="validTo")
    scheduled_expire_time: int | None = Field(default=None, alias="scheduledExpireTime")
    revocation_reason: str | None = Field(default=None, alias="revocationReason")
    token_mode: str | None = Field(default=None, alias="tokenMode")
    #####
    # Scoped resource properties
    #####
    scoped_resource_metadata: ScopedResourceMetadata | None = Field(
        default=None, alias="scopedResourceMetadata"
    )
    scoped_resource_permissions: list[ScopedResourcePermission] | None = Field(
        default=None, alias="scopedResourcePermissions"
    )


class ApiTokenCreateServiceAccountRequest(ApiTokenCreateBaseRequest):
    """ApiToken user creation request model."""

    #####
    # User-related properties
    #####
    pass


class ApiTokenCreateUserRequest(ApiTokenCreateBaseRequest):
    """ApiToken user creation request model."""

    #####
    # User-related properties
    #####
    email: str | None = None
    username: str | None = None
    encoded_password: str | None = Field(default=None, alias="encodedPassword")
    #####


class ApiTokenCreatePgpRequest(ApiTokenBaseModel):
    """ApiToken user creation request model."""

    #####
    # PGP key properties
    #####
    pgp_identities: list[PgpIdentity] | None = Field(default=None, alias="pgpIdentities")
    pgp_is_sub_key: bool | None = Field(default=None, alias="pgpIsSubKey")
    pgp_key_algorithm: str | None = Field(default=None, alias="pgpKeyAlgorithm")
    pgp_key_id: str | None = Field(default=None, alias="pgpKeyId")
    pgp_key_usage: list[str] | None = Field(default=None, alias="pgpKeyUsage")
    pgp_parent_key_id: str | None = Field(default=None, alias="pgpParentKeyId")
    pgp_primary_identity: PgpIdentity | None = Field(default=None, alias="pgpPrimaryIdentity")
    pgp_primary_user_id: str | None = Field(default=None, alias="pgpPrimaryPgpId")
    #####
    # SSH key properties
    #####
    ssh_key_content: str | None = Field(default=None, alias="sshKeyContent")
    ssh_key_usage: list[str] | None = Field(default=None, alias="sshKeyUsage")


class ApiTokenCreatePgpRequest(ApiTokenBaseModel):
    """ApiToken user creation request model."""

    #####
    # SSH key properties
    #####
    ssh_key_content: str | None = Field(default=None, alias="sshKeyContent")
    ssh_key_usage: list[str] | None = Field(default=None, alias="sshKeyUsage")


class ApiTokenCreateSshRequest(ApiTokenBaseModel):
    """ApiToken ssh creation request model."""

    #####
    # SSH key properties
    #####
    ssh_key_content: str | None = Field(default=None, alias="sshKeyContent")
    ssh_key_usage: list[str] | None = Field(default=None, alias="sshKeyUsage")
