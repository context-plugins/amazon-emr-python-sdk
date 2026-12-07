from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InvalidRequestExceptionError(SdkBaseModel):
    error_code: Optional[str] = Field(default=UNSET, alias="ErrorCode")
    """The error code associated with the exception."""

    message: Optional[str] = Field(default=UNSET, alias="Message")
    """The message associated with the exception."""


class InvalidRequestExceptionErrorDict(TypedDict):
    error_code: NotRequired[str]
    message: NotRequired[str]
