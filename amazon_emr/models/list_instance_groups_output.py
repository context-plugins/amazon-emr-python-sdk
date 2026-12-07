from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .instance_group import InstanceGroup, InstanceGroupDict


class ListInstanceGroupsOutput(SdkBaseModel):
    instance_groups: Optional[list[InstanceGroup]] = Field(default=UNSET, alias="InstanceGroups")
    """The list of instance groups for the cluster and given filters."""

    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """The pagination token that indicates the next set of results to retrieve."""


class ListInstanceGroupsOutputDict(TypedDict):
    instance_groups: NotRequired[list[InstanceGroupDict]]
    marker: NotRequired[str]
