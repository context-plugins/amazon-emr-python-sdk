from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TerminateSessionResponse(SdkBaseModel):
    application_id: str = Field(alias="applicationId")
    """The output contains the application ID on which the session was terminated."""

    session_id: str = Field(alias="sessionId")
    """The output contains the ID of the terminated session."""


class TerminateSessionResponseDict(TypedDict):
    application_id: str
    session_id: str
