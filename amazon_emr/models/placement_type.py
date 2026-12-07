from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PlacementType(SdkBaseModel):
    availability_zone: Optional[str] = Field(default=UNSET, alias="AvailabilityZone")
    """The Amazon EC2 Availability Zone for the cluster. AvailabilityZone is used for uniform instance groups, while
    AvailabilityZones (plural) is used for instance fleets."""

    availability_zones: Optional[list[str]] = Field(default=UNSET, alias="AvailabilityZones")
    """When multiple Availability Zones are specified, Amazon EMR evaluates them and launches instances in the optimal
    Availability Zone. AvailabilityZones is used for instance fleets, while AvailabilityZone (singular) is used for
    uniform instance groups. The instance fleet configuration is available only in Amazon EMR releases 4.8.0 and later,
    excluding 5.0.x versions."""


class PlacementTypeDict(TypedDict):
    availability_zone: NotRequired[str]
    availability_zones: NotRequired[list[str]]
