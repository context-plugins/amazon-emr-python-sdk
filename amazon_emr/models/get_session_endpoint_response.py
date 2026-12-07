from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class GetSessionEndpointResponse(SdkBaseModel):
    application_id: str = Field(alias="applicationId")
    """The output contains the ID of the application."""

    session_id: str = Field(alias="sessionId")
    """The output contains the ID of the session."""

    endpoint: str
    """The endpoint URL for connecting to the session."""

    auth_token: str = Field(alias="authToken")
    """The authentication token for connecting to the session endpoint. Call GetSessionEndpoint again to obtain a new
    token before it expires."""

    auth_token_expires_at: RFC3339DateTime = Field(alias="authTokenExpiresAt")
    """The expiration time of the authentication token."""


class GetSessionEndpointResponseDict(TypedDict):
    application_id: str
    session_id: str
    endpoint: str
    auth_token: str
    auth_token_expires_at: RFC3339DateTime
