from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ScriptBootstrapActionConfig(SdkBaseModel):
    path: str = Field(alias="Path")
    """Location in Amazon S3 of the script to run during a bootstrap action."""

    args: Optional[list[str]] = Field(default=UNSET, alias="Args")
    """A list of command line arguments to pass to the bootstrap action script."""


class ScriptBootstrapActionConfigDict(TypedDict):
    path: str
    args: NotRequired[list[str]]
