from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RequestThrottledExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET


class RequestThrottledExceptionErrorDict(TypedDict):
    message: NotRequired[str]
