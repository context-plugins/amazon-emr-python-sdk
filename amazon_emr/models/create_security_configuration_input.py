from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateSecurityConfigurationInput(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the security configuration."""

    security_configuration: str = Field(alias="SecurityConfiguration")
    """The security configuration details in JSON format. For JSON parameters and examples, see Use Security
    Configurations to Set Up Cluster Security in the Amazon EMR Management Guide."""


class CreateSecurityConfigurationInputDict(TypedDict):
    name: str
    security_configuration: str
