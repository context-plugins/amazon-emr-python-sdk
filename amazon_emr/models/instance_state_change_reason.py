from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.code_instance_state_change_reason import CodeInstanceStateChangeReasonOrStr


class InstanceStateChangeReason(SdkBaseModel):
    code: Optional[CodeInstanceStateChangeReasonOrStr] = Field(default=UNSET, alias="Code")
    """The programmable code for the state change reason."""

    message: Optional[str] = Field(default=UNSET, alias="Message")
    """The status change reason description."""


class InstanceStateChangeReasonDict(TypedDict):
    code: NotRequired[CodeInstanceStateChangeReasonOrStr]
    message: NotRequired[str]
