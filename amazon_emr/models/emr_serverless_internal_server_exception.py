from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class EmrServerlessInternalServerException(SdkBaseModel):
    message: str


class EmrServerlessInternalServerExceptionDict(TypedDict):
    message: str
