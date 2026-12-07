from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.session_state import SessionStateOrStr


class ListSessionsInput(SdkBaseModel):
    cluster_id: str = Field(alias="ClusterId")
    """The ID of the cluster to list sessions for."""

    session_states: Optional[list[SessionStateOrStr]] = Field(default=UNSET, alias="SessionStates")
    """An optional filter that limits the results to sessions in the specified states."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination token returned by a previous ListSessions call. Use it to retrieve the next page of results."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of sessions to return in each page of results."""


class ListSessionsInputDict(TypedDict):
    cluster_id: str
    session_states: NotRequired[list[SessionStateOrStr]]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
