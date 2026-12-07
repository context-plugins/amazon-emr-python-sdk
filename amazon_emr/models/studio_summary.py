from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.auth_mode import AuthModeOrStr


class StudioSummary(SdkBaseModel):
    studio_id: Optional[str] = Field(default=UNSET, alias="StudioId")
    """The ID of the Amazon EMR Studio."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the Amazon EMR Studio."""

    vpc_id: Optional[str] = Field(default=UNSET, alias="VpcId")
    """The ID of the Virtual Private Cloud (Amazon VPC) associated with the Amazon EMR Studio."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The detailed description of the Amazon EMR Studio."""

    url: Optional[str] = Field(default=UNSET, alias="Url")
    """The unique access URL of the Amazon EMR Studio."""

    auth_mode: Optional[AuthModeOrStr] = Field(default=UNSET, alias="AuthMode")
    """Specifies whether the Studio authenticates users using IAM or IAM Identity Center."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationTime")
    """The time when the Amazon EMR Studio was created."""


class StudioSummaryDict(TypedDict):
    studio_id: NotRequired[str]
    name: NotRequired[str]
    vpc_id: NotRequired[str]
    description: NotRequired[str]
    url: NotRequired[str]
    auth_mode: NotRequired[AuthModeOrStr]
    creation_time: NotRequired[RFC3339DateTime]
