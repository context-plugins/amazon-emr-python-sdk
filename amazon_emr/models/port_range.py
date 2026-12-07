from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PortRange(SdkBaseModel):
    min_range: int = Field(alias="MinRange")
    """The smallest port number in a specified range of port numbers."""

    max_range: Optional[int] = Field(default=UNSET, alias="MaxRange")
    """The smallest port number in a specified range of port numbers."""


class PortRangeDict(TypedDict):
    min_range: int
    max_range: NotRequired[int]
