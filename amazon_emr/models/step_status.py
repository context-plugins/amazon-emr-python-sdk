from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.state_amazon_emr_step_api import StateAmazonEmrStepApiOrStr
from .failure_details import FailureDetails, FailureDetailsDict
from .step_state_change_reason import StepStateChangeReason, StepStateChangeReasonDict
from .step_timeline import StepTimeline, StepTimelineDict


class StepStatus(SdkBaseModel):
    state: Optional[StateAmazonEmrStepApiOrStr] = Field(default=UNSET, alias="State")
    """The execution state of the cluster step."""

    state_change_reason: Optional[StepStateChangeReason] = Field(default=UNSET, alias="StateChangeReason")
    failure_details: Optional[FailureDetails] = Field(default=UNSET, alias="FailureDetails")
    timeline: Optional[StepTimeline] = Field(default=UNSET, alias="Timeline")


class StepStatusDict(TypedDict):
    state: NotRequired[StateAmazonEmrStepApiOrStr]
    state_change_reason: NotRequired[StepStateChangeReasonDict]
    failure_details: NotRequired[FailureDetailsDict]
    timeline: NotRequired[StepTimelineDict]
