from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.code_instance_group_state_change_reason import CodeInstanceGroupStateChangeReasonOrStr


class InstanceGroupStateChangeReason(SdkBaseModel):
    code: Optional[CodeInstanceGroupStateChangeReasonOrStr] = Field(default=UNSET, alias="Code")
    """The programmable code for the state change reason."""

    message: Optional[str] = Field(default=UNSET, alias="Message")
    """The status change reason description."""


class InstanceGroupStateChangeReasonDict(TypedDict):
    code: NotRequired[CodeInstanceGroupStateChangeReasonOrStr]
    message: NotRequired[str]
