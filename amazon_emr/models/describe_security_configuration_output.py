from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class DescribeSecurityConfigurationOutput(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the security configuration."""

    security_configuration: Optional[str] = Field(default=UNSET, alias="SecurityConfiguration")
    """The security configuration details in JSON format."""

    creation_date_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationDateTime")
    """The date and time the security configuration was created"""


class DescribeSecurityConfigurationOutputDict(TypedDict):
    name: NotRequired[str]
    security_configuration: NotRequired[str]
    creation_date_time: NotRequired[RFC3339DateTime]
