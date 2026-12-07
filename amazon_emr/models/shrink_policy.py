from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .instance_resize_policy import InstanceResizePolicy, InstanceResizePolicyDict


class ShrinkPolicy(SdkBaseModel):
    decommission_timeout: Optional[int] = Field(default=UNSET, alias="DecommissionTimeout")
    """The desired timeout for decommissioning an instance. Overrides the default YARN decommissioning timeout."""

    instance_resize_policy: Optional[InstanceResizePolicy] = Field(default=UNSET, alias="InstanceResizePolicy")


class ShrinkPolicyDict(TypedDict):
    decommission_timeout: NotRequired[int]
    instance_resize_policy: NotRequired[InstanceResizePolicyDict]
