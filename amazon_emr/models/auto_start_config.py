from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AutoStartConfig(SdkBaseModel):
    enabled: Optional[bool] = UNSET
    """Enables the application to automatically start on job submission. Defaults to true."""


class AutoStartConfigDict(TypedDict):
    enabled: NotRequired[bool]
