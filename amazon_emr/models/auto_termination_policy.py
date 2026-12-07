from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AutoTerminationPolicy(SdkBaseModel):
    idle_timeout: Optional[int] = Field(default=UNSET, alias="IdleTimeout")
    """Specifies the amount of idle time in seconds after which the cluster automatically terminates. You can specify a
    minimum of 60 seconds and a maximum of 604800 seconds (seven days)."""


class AutoTerminationPolicyDict(TypedDict):
    idle_timeout: NotRequired[int]
