from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .auto_termination_policy import AutoTerminationPolicy, AutoTerminationPolicyDict


class GetAutoTerminationPolicyOutput(SdkBaseModel):
    auto_termination_policy: Optional[AutoTerminationPolicy] = Field(default=UNSET, alias="AutoTerminationPolicy")


class GetAutoTerminationPolicyOutputDict(TypedDict):
    auto_termination_policy: NotRequired[AutoTerminationPolicyDict]
