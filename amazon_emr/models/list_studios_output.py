from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .studio_summary import StudioSummary, StudioSummaryDict


class ListStudiosOutput(SdkBaseModel):
    studios: Optional[list[StudioSummary]] = Field(default=UNSET, alias="Studios")
    """The list of Studio summary objects."""

    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """The pagination token that indicates the next set of results to retrieve."""


class ListStudiosOutputDict(TypedDict):
    studios: NotRequired[list[StudioSummaryDict]]
    marker: NotRequired[str]
