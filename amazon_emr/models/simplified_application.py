from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SimplifiedApplication(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The returned release label application name. For example, hadoop."""

    version: Optional[str] = Field(default=UNSET, alias="Version")
    """The returned release label application version. For example, 3.2.1."""


class SimplifiedApplicationDict(TypedDict):
    name: NotRequired[str]
    version: NotRequired[str]
