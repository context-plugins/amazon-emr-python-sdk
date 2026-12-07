from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RequestThrottledException(SdkBaseModel):
    message: Optional[str] = UNSET


class RequestThrottledExceptionDict(TypedDict):
    message: NotRequired[str]
