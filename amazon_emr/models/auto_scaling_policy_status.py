from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .auto_scaling_policy_state_change_reason import (
    AutoScalingPolicyStateChangeReason,
    AutoScalingPolicyStateChangeReasonDict,
)
from .enums.state_amazon_emr_instance_group_api import StateAmazonEmrInstanceGroupApiOrStr


class AutoScalingPolicyStatus(SdkBaseModel):
    state: Optional[StateAmazonEmrInstanceGroupApiOrStr] = Field(default=UNSET, alias="State")
    """Indicates the status of the automatic scaling policy."""

    state_change_reason: Optional[AutoScalingPolicyStateChangeReason] = Field(default=UNSET, alias="StateChangeReason")


class AutoScalingPolicyStatusDict(TypedDict):
    state: NotRequired[StateAmazonEmrInstanceGroupApiOrStr]
    state_change_reason: NotRequired[AutoScalingPolicyStateChangeReasonDict]
