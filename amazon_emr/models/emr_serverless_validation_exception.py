from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class EmrServerlessValidationException(SdkBaseModel):
    message: str


class EmrServerlessValidationExceptionDict(TypedDict):
    message: str
