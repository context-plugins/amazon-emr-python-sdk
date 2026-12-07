from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InstanceResizePolicy(SdkBaseModel):
    instances_to_terminate: Optional[list[str]] = Field(default=UNSET, alias="InstancesToTerminate")
    """Specific list of instances to be terminated when shrinking an instance group."""

    instances_to_protect: Optional[list[str]] = Field(default=UNSET, alias="InstancesToProtect")
    """Specific list of instances to be protected when shrinking an instance group."""

    instance_termination_timeout: Optional[int] = Field(default=UNSET, alias="InstanceTerminationTimeout")
    """Decommissioning timeout override for the specific list of instances to be terminated."""


class InstanceResizePolicyDict(TypedDict):
    instances_to_terminate: NotRequired[list[str]]
    instances_to_protect: NotRequired[list[str]]
    instance_termination_timeout: NotRequired[int]
