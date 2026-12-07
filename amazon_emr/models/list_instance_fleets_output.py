from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .instance_fleet import InstanceFleet, InstanceFleetDict


class ListInstanceFleetsOutput(SdkBaseModel):
    instance_fleets: Optional[list[InstanceFleet]] = Field(default=UNSET, alias="InstanceFleets")
    """The list of instance fleets for the cluster and given filters."""

    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """The pagination token that indicates the next set of results to retrieve."""


class ListInstanceFleetsOutputDict(TypedDict):
    instance_fleets: NotRequired[list[InstanceFleetDict]]
    marker: NotRequired[str]
