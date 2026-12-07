from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ErrorDetail(SdkBaseModel):
    error_code: Optional[str] = Field(default=UNSET, alias="ErrorCode")
    """The name or code associated with the error."""

    error_data: Optional[list[str]] = Field(default=UNSET, alias="ErrorData")
    """A list of key value pairs that provides contextual information about why an error occured."""

    error_message: Optional[str] = Field(default=UNSET, alias="ErrorMessage")
    """A message that describes the error."""


class ErrorDetailDict(TypedDict):
    error_code: NotRequired[str]
    error_data: NotRequired[list[str]]
    error_message: NotRequired[str]
