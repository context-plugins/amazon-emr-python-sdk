from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AutoStopConfig(SdkBaseModel):
    enabled: Optional[bool] = UNSET
    """Enables the application to automatically stop after a certain amount of time being idle. Defaults to true."""

    idle_timeout_minutes: Optional[int] = Field(default=UNSET, alias="idleTimeoutMinutes")
    """The amount of idle time in minutes after which your application will automatically stop. Defaults to 15
    minutes."""


class AutoStopConfigDict(TypedDict):
    enabled: NotRequired[bool]
    idle_timeout_minutes: NotRequired[int]
