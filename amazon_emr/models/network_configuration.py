from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class NetworkConfiguration(SdkBaseModel):
    subnet_ids: Optional[list[str]] = Field(default=UNSET, alias="subnetIds")
    """The array of subnet Ids for customer VPC connectivity."""

    security_group_ids: Optional[list[str]] = Field(default=UNSET, alias="securityGroupIds")
    """The array of security group Ids for customer VPC connectivity."""


class NetworkConfigurationDict(TypedDict):
    subnet_ids: NotRequired[list[str]]
    security_group_ids: NotRequired[list[str]]
