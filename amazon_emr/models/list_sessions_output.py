from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .session import Session, SessionDict


class ListSessionsOutput(SdkBaseModel):
    sessions: Optional[list[Session]] = Field(default=UNSET, alias="Sessions")
    """The sessions that match the request."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination token to use in a subsequent ListSessions call to retrieve the next page of results. This field is
    absent when there are no more results."""


class ListSessionsOutputDict(TypedDict):
    sessions: NotRequired[list[SessionDict]]
    next_token: NotRequired[str]
