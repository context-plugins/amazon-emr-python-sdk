from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .credentials import Credentials, CredentialsDict


class GetSessionEndpointOutput(SdkBaseModel):
    endpoint: str = Field(alias="Endpoint")
    """The Spark Connect endpoint URL to use in the PySpark client."""

    auth_token: Optional[str] = Field(default=UNSET, alias="AuthToken")
    """A time-limited authentication token used to connect to the Spark Connect endpoint."""

    auth_token_expiration_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="AuthTokenExpirationTime")
    """The time at which the authentication token expires. After this time, call GetSessionEndpoint again to obtain a
    new token."""

    credentials: Optional[Credentials] = Field(default=UNSET, alias="Credentials")
    """Exactly one member is set."""


class GetSessionEndpointOutputDict(TypedDict):
    endpoint: str
    auth_token: NotRequired[str]
    auth_token_expiration_time: NotRequired[RFC3339DateTime]
    credentials: NotRequired[CredentialsDict]
