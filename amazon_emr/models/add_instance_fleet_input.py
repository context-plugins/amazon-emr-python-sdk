from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .instance_fleet_config import InstanceFleetConfig, InstanceFleetConfigDict


class AddInstanceFleetInput(SdkBaseModel):
    cluster_id: str = Field(alias="ClusterId")
    """The unique identifier of the cluster."""

    instance_fleet: InstanceFleetConfig = Field(alias="InstanceFleet")


class AddInstanceFleetInputDict(TypedDict):
    cluster_id: str
    instance_fleet: InstanceFleetConfigDict
