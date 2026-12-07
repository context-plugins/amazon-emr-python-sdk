from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .instance import Instance, InstanceDict


class ListInstancesOutput(SdkBaseModel):
    instances: Optional[list[Instance]] = Field(default=UNSET, alias="Instances")
    """The list of instances for the cluster and given filters."""

    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """The pagination token that indicates the next set of results to retrieve."""


class ListInstancesOutputDict(TypedDict):
    instances: NotRequired[list[InstanceDict]]
    marker: NotRequired[str]
