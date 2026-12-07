from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EksRequestThrottledException(SdkBaseModel):
    message: Optional[str] = UNSET


class EksRequestThrottledExceptionDict(TypedDict):
    message: NotRequired[str]
