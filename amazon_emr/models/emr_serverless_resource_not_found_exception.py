from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class EmrServerlessResourceNotFoundException(SdkBaseModel):
    message: str


class EmrServerlessResourceNotFoundExceptionDict(TypedDict):
    message: str
