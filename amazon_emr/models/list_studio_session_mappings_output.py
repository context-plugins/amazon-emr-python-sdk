from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .session_mapping_summary import SessionMappingSummary, SessionMappingSummaryDict


class ListStudioSessionMappingsOutput(SdkBaseModel):
    session_mappings: Optional[list[SessionMappingSummary]] = Field(default=UNSET, alias="SessionMappings")
    """A list of session mapping summary objects. Each object includes session mapping details such as creation time,
    identity type (user or group), and Amazon EMR Studio ID."""

    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """The pagination token that indicates the next set of results to retrieve."""


class ListStudioSessionMappingsOutputDict(TypedDict):
    session_mappings: NotRequired[list[SessionMappingSummaryDict]]
    marker: NotRequired[str]
