from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InternalServerException(SdkBaseModel):
    message: Optional[str] = Field(default=UNSET, alias="Message")
    """The message associated with the exception."""


class InternalServerExceptionDict(TypedDict):
    message: NotRequired[str]
