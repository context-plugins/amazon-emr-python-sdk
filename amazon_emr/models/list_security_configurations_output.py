from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .security_configuration_summary import SecurityConfigurationSummary, SecurityConfigurationSummaryDict


class ListSecurityConfigurationsOutput(SdkBaseModel):
    security_configurations: Optional[list[SecurityConfigurationSummary]] = Field(
        default=UNSET, alias="SecurityConfigurations"
    )
    """The creation date and time, and name, of each security configuration."""

    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """A pagination token that indicates the next set of results to retrieve. Include the marker in the next
    ListSecurityConfiguration call to retrieve the next page of results, if required."""


class ListSecurityConfigurationsOutputDict(TypedDict):
    security_configurations: NotRequired[list[SecurityConfigurationSummaryDict]]
    marker: NotRequired[str]
