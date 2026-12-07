from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Command(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the command."""

    script_path: Optional[str] = Field(default=UNSET, alias="ScriptPath")
    """The Amazon S3 location of the command script."""

    args: Optional[list[str]] = Field(default=UNSET, alias="Args")
    """Arguments for Amazon EMR to pass to the command for execution."""


class CommandDict(TypedDict):
    name: NotRequired[str]
    script_path: NotRequired[str]
    args: NotRequired[list[str]]
