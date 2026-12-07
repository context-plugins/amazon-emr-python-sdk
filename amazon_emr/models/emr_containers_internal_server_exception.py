from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EmrContainersInternalServerException(SdkBaseModel):
    message: Optional[str] = UNSET


class EmrContainersInternalServerExceptionDict(TypedDict):
    message: NotRequired[str]
