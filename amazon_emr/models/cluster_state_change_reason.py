from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.code import CodeOrStr


class ClusterStateChangeReason(SdkBaseModel):
    code: Optional[CodeOrStr] = Field(default=UNSET, alias="Code")
    """The programmatic code for the state change reason."""

    message: Optional[str] = Field(default=UNSET, alias="Message")
    """The descriptive message for the state change reason."""


class ClusterStateChangeReasonDict(TypedDict):
    code: NotRequired[CodeOrStr]
    message: NotRequired[str]
