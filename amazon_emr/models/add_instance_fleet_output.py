from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AddInstanceFleetOutput(SdkBaseModel):
    cluster_id: Optional[str] = Field(default=UNSET, alias="ClusterId")
    """The unique identifier of the cluster."""

    instance_fleet_id: Optional[str] = Field(default=UNSET, alias="InstanceFleetId")
    """The unique identifier of the instance fleet."""

    cluster_arn: Optional[str] = Field(default=UNSET, alias="ClusterArn")
    """The Amazon Resource Name of the cluster."""


class AddInstanceFleetOutputDict(TypedDict):
    cluster_id: NotRequired[str]
    instance_fleet_id: NotRequired[str]
    cluster_arn: NotRequired[str]
