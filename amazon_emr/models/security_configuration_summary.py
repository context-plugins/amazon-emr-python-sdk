from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class SecurityConfigurationSummary(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the security configuration."""

    creation_date_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationDateTime")
    """The date and time the security configuration was created."""


class SecurityConfigurationSummaryDict(TypedDict):
    name: NotRequired[str]
    creation_date_time: NotRequired[RFC3339DateTime]
