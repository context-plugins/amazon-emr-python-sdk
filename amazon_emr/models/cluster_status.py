from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cluster_state_change_reason import ClusterStateChangeReason, ClusterStateChangeReasonDict
from .cluster_timeline import ClusterTimeline, ClusterTimelineDict
from .enums.state import StateOrStr
from .error_detail import ErrorDetail, ErrorDetailDict


class ClusterStatus(SdkBaseModel):
    state: Optional[StateOrStr] = Field(default=UNSET, alias="State")
    """The current state of the cluster."""

    state_change_reason: Optional[ClusterStateChangeReason] = Field(default=UNSET, alias="StateChangeReason")
    timeline: Optional[ClusterTimeline] = Field(default=UNSET, alias="Timeline")
    error_details: Optional[list[ErrorDetail]] = Field(default=UNSET, alias="ErrorDetails")
    """A list of tuples that provides information about the errors that caused a cluster to terminate. This structure
    can contain up to 10 different ErrorDetail tuples."""


class ClusterStatusDict(TypedDict):
    state: NotRequired[StateOrStr]
    state_change_reason: NotRequired[ClusterStateChangeReasonDict]
    timeline: NotRequired[ClusterTimelineDict]
    error_details: NotRequired[list[ErrorDetailDict]]
