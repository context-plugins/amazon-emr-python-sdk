from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class CreateSecurityConfigurationOutput(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the security configuration."""

    creation_date_time: RFC3339DateTime = Field(alias="CreationDateTime")
    """The date and time the security configuration was created."""


class CreateSecurityConfigurationOutputDict(TypedDict):
    name: str
    creation_date_time: RFC3339DateTime
