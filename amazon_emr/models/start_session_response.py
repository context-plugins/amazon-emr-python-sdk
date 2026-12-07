from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class StartSessionResponse(SdkBaseModel):
    application_id: str = Field(alias="applicationId")
    """The output contains the application ID on which the session was started."""

    session_id: str = Field(alias="sessionId")
    """The output contains the ID of the session."""

    arn: str
    """The output contains the ARN of the session."""


class StartSessionResponseDict(TypedDict):
    application_id: str
    session_id: str
    arn: str
