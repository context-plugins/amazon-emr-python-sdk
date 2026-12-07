from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Application(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the application."""

    version: Optional[str] = Field(default=UNSET, alias="Version")
    """The version of the application."""

    args: Optional[list[str]] = Field(default=UNSET, alias="Args")
    """Arguments for Amazon EMR to pass to the application."""

    additional_info: Optional[dict[str, str]] = Field(default=UNSET, alias="AdditionalInfo")
    """This option is for advanced users only. This is meta information about third-party applications that third-party
    vendors use for testing purposes."""


class ApplicationDict(TypedDict):
    name: NotRequired[str]
    version: NotRequired[str]
    args: NotRequired[list[str]]
    additional_info: NotRequired[dict[str, str]]
