from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .security_configuration import SecurityConfiguration, SecurityConfigurationDict


class ListSecurityConfigurationsResponse(SdkBaseModel):
    security_configurations: Optional[list[SecurityConfiguration]] = Field(
        default=UNSET, alias="securityConfigurations"
    )
    """The list of returned security configurations."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token for the next set of security configurations to return."""


class ListSecurityConfigurationsResponseDict(TypedDict):
    security_configurations: NotRequired[list[SecurityConfigurationDict]]
    next_token: NotRequired[str]
