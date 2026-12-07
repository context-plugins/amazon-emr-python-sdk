from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MetricDimension(SdkBaseModel):
    key: Optional[str] = Field(default=UNSET, alias="Key")
    """The dimension name."""

    value: Optional[str] = Field(default=UNSET, alias="Value")
    """The dimension value."""


class MetricDimensionDict(TypedDict):
    key: NotRequired[str]
    value: NotRequired[str]
