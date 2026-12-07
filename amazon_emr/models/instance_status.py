from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.state_instance_status import StateInstanceStatusOrStr
from .instance_state_change_reason import InstanceStateChangeReason, InstanceStateChangeReasonDict
from .instance_timeline import InstanceTimeline, InstanceTimelineDict


class InstanceStatus(SdkBaseModel):
    state: Optional[StateInstanceStatusOrStr] = Field(default=UNSET, alias="State")
    """The current state of the instance."""

    state_change_reason: Optional[InstanceStateChangeReason] = Field(default=UNSET, alias="StateChangeReason")
    timeline: Optional[InstanceTimeline] = Field(default=UNSET, alias="Timeline")


class InstanceStatusDict(TypedDict):
    state: NotRequired[StateInstanceStatusOrStr]
    state_change_reason: NotRequired[InstanceStateChangeReasonDict]
    timeline: NotRequired[InstanceTimelineDict]
