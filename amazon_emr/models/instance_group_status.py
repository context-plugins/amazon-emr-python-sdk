from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.state_instance_group_status import StateInstanceGroupStatusOrStr
from .instance_group_state_change_reason import InstanceGroupStateChangeReason, InstanceGroupStateChangeReasonDict
from .instance_group_timeline import InstanceGroupTimeline, InstanceGroupTimelineDict


class InstanceGroupStatus(SdkBaseModel):
    state: Optional[StateInstanceGroupStatusOrStr] = Field(default=UNSET, alias="State")
    """The current state of the instance group."""

    state_change_reason: Optional[InstanceGroupStateChangeReason] = Field(default=UNSET, alias="StateChangeReason")
    timeline: Optional[InstanceGroupTimeline] = Field(default=UNSET, alias="Timeline")


class InstanceGroupStatusDict(TypedDict):
    state: NotRequired[StateInstanceGroupStatusOrStr]
    state_change_reason: NotRequired[InstanceGroupStateChangeReasonDict]
    timeline: NotRequired[InstanceGroupTimelineDict]
