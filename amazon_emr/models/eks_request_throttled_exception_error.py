from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EksRequestThrottledExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET


class EksRequestThrottledExceptionErrorDict(TypedDict):
    message: NotRequired[str]
