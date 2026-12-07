from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteSecurityConfigurationInput(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the security configuration."""


class DeleteSecurityConfigurationInputDict(TypedDict):
    name: str
