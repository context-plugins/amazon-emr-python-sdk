from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .auto_termination_policy import AutoTerminationPolicy, AutoTerminationPolicyDict


class PutAutoTerminationPolicyInput(SdkBaseModel):
    cluster_id: str = Field(alias="ClusterId")
    """Specifies the ID of the Amazon EMR cluster to which the auto-termination policy will be attached."""

    auto_termination_policy: Optional[AutoTerminationPolicy] = Field(default=UNSET, alias="AutoTerminationPolicy")


class PutAutoTerminationPolicyInputDict(TypedDict):
    cluster_id: str
    auto_termination_policy: NotRequired[AutoTerminationPolicyDict]
