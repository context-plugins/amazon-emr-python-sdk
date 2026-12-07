from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.code_amazon_emr_instance_group_api import CodeAmazonEmrInstanceGroupApiOrStr


class AutoScalingPolicyStateChangeReason(SdkBaseModel):
    code: Optional[CodeAmazonEmrInstanceGroupApiOrStr] = Field(default=UNSET, alias="Code")
    """The code indicating the reason for the change in status.USER_REQUEST indicates that the scaling policy status was
    changed by a user. PROVISION_FAILURE indicates that the status change was because the policy failed to provision.
    CLEANUP_FAILURE indicates an error."""

    message: Optional[str] = Field(default=UNSET, alias="Message")
    """A friendly, more verbose message that accompanies an automatic scaling policy state change."""


class AutoScalingPolicyStateChangeReasonDict(TypedDict):
    code: NotRequired[CodeAmazonEmrInstanceGroupApiOrStr]
    message: NotRequired[str]
