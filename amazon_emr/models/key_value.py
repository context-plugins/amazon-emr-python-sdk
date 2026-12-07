from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class KeyValue(SdkBaseModel):
    key: Optional[str] = Field(default=UNSET, alias="Key")
    """The unique identifier of a key-value pair."""

    value: Optional[str] = Field(default=UNSET, alias="Value")
    """The value part of the identified key."""


class KeyValueDict(TypedDict):
    key: NotRequired[str]
    value: NotRequired[str]
