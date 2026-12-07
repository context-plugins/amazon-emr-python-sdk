from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .instance_fleet_modify_config import InstanceFleetModifyConfig, InstanceFleetModifyConfigDict


class ModifyInstanceFleetInput(SdkBaseModel):
    cluster_id: str = Field(alias="ClusterId")
    """The unique identifier of the cluster."""

    instance_fleet: InstanceFleetModifyConfig = Field(alias="InstanceFleet")


class ModifyInstanceFleetInputDict(TypedDict):
    cluster_id: str
    instance_fleet: InstanceFleetModifyConfigDict
