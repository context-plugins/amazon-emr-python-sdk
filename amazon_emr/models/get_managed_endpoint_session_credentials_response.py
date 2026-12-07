from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .emr_containers_credentials import EmrContainersCredentials, EmrContainersCredentialsDict


class GetManagedEndpointSessionCredentialsResponse(SdkBaseModel):
    id: Optional[str] = UNSET
    """The identifier of the session token returned."""

    credentials: Optional[EmrContainersCredentials] = UNSET
    """Exactly one member is set."""

    endpoint_credentials: Optional[EmrContainersCredentials] = Field(default=UNSET, alias="endpointCredentials")
    """Exactly one member is set."""

    expires_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="expiresAt")
    """The date and time when the session token will expire."""


class GetManagedEndpointSessionCredentialsResponseDict(TypedDict):
    id: NotRequired[str]
    credentials: NotRequired[EmrContainersCredentialsDict]
    endpoint_credentials: NotRequired[EmrContainersCredentialsDict]
    expires_at: NotRequired[RFC3339DateTime]
