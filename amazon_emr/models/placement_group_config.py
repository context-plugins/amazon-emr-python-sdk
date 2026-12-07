from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.instance_role import InstanceRoleOrStr
from .enums.placement_strategy import PlacementStrategyOrStr


class PlacementGroupConfig(SdkBaseModel):
    instance_role: InstanceRoleOrStr = Field(alias="InstanceRole")
    """Role of the instance in the cluster. Starting with Amazon EMR release 5.23.0, the only supported instance role is
    MASTER."""

    placement_strategy: Optional[PlacementStrategyOrStr] = Field(default=UNSET, alias="PlacementStrategy")
    """Amazon EC2 Placement Group strategy associated with instance role. Starting with Amazon EMR release 5.23.0, the
    only supported placement strategy is SPREAD for the MASTER instance role."""


class PlacementGroupConfigDict(TypedDict):
    instance_role: InstanceRoleOrStr
    placement_strategy: NotRequired[PlacementStrategyOrStr]
