from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class EmrServerlessResourceNotFoundExceptionError(SdkBaseModel):
    message: str


class EmrServerlessResourceNotFoundExceptionErrorDict(TypedDict):
    message: str
