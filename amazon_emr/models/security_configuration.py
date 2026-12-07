from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .security_configuration_data import SecurityConfigurationData, SecurityConfigurationDataDict


class SecurityConfiguration(SdkBaseModel):
    id: Optional[str] = UNSET
    """The ID of the security configuration."""

    name: Optional[str] = UNSET
    """The name of the security configuration."""

    arn: Optional[str] = UNSET
    """The ARN (Amazon Resource Name) of the security configuration."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The date and time that the job run was created."""

    created_by: Optional[str] = Field(default=UNSET, alias="createdBy")
    """The user who created the job run."""

    security_configuration_data: Optional[SecurityConfigurationData] = Field(
        default=UNSET, alias="securityConfigurationData"
    )
    tags: Optional[dict[str, str]] = UNSET
    """The tags to assign to the security configuration."""


class SecurityConfigurationDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
    arn: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    created_by: NotRequired[str]
    security_configuration_data: NotRequired[SecurityConfigurationDataDict]
    tags: NotRequired[dict[str, str]]
