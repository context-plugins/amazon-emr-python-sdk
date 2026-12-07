from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.state_amazon_emr_instance_fleet_api import StateAmazonEmrInstanceFleetApiOrStr
from .instance_fleet_state_change_reason import InstanceFleetStateChangeReason, InstanceFleetStateChangeReasonDict
from .instance_fleet_timeline import InstanceFleetTimeline, InstanceFleetTimelineDict


class InstanceFleetStatus(SdkBaseModel):
    state: Optional[StateAmazonEmrInstanceFleetApiOrStr] = Field(default=UNSET, alias="State")
    """A code representing the instance fleet status. PROVISIONING—The instance fleet is provisioning Amazon EC2
    resources and is not yet ready to run jobs. BOOTSTRAPPING—Amazon EC2 instances and other resources have been
    provisioned and the bootstrap actions specified for the instances are underway. RUNNING—Amazon EC2 instances and
    other resources are running. They are either executing jobs or waiting to execute jobs. RESIZING—A resize operation
    is underway. Amazon EC2 instances are either being added or removed. SUSPENDED—A resize operation could not
    complete. Existing Amazon EC2 instances are runn"""

    state_change_reason: Optional[InstanceFleetStateChangeReason] = Field(default=UNSET, alias="StateChangeReason")
    timeline: Optional[InstanceFleetTimeline] = Field(default=UNSET, alias="Timeline")


class InstanceFleetStatusDict(TypedDict):
    state: NotRequired[StateAmazonEmrInstanceFleetApiOrStr]
    state_change_reason: NotRequired[InstanceFleetStateChangeReasonDict]
    timeline: NotRequired[InstanceFleetTimelineDict]
