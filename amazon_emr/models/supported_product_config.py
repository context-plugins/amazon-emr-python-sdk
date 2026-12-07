from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SupportedProductConfig(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the product configuration."""

    args: Optional[list[str]] = Field(default=UNSET, alias="Args")
    """The list of user-supplied arguments."""


class SupportedProductConfigDict(TypedDict):
    name: NotRequired[str]
    args: NotRequired[list[str]]
