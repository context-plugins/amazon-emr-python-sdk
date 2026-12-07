from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeSecurityConfigurationInput(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the security configuration."""


class DescribeSecurityConfigurationInputDict(TypedDict):
    name: str
