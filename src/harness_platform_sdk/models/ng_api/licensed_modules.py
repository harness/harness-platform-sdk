"""LicensedModules resource models for Harness SDK.

Defines request/response models for licensedmodules CRUD operations.
"""

from __future__ import annotations

from pydantic import Field

from harness_platform_sdk.base_model import HarnessModel


class LicensedModulesResponse(HarnessModel):
    """LicensedModules resource response model.

    Used for both get() and list() item responses.
    """

    identifier: str
