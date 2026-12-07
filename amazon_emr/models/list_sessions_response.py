from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .session_summary import SessionSummary, SessionSummaryDict


class ListSessionsResponse(SdkBaseModel):
    sessions: list[SessionSummary]
    """The output lists information about the specified sessions."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The output displays the token for the next set of session results. This is required for pagination and is
    available as a response of the previous request."""


class ListSessionsResponseDict(TypedDict):
    sessions: list[SessionSummaryDict]
    next_token: NotRequired[str]
