from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .credentials import Credentials, CredentialsDict


class GetClusterSessionCredentialsOutput(SdkBaseModel):
    credentials: Optional[Credentials] = Field(default=UNSET, alias="Credentials")
    """Exactly one member is set."""

    expires_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ExpiresAt")
    """The time when the credentials that are returned by the GetClusterSessionCredentials API expire."""


class GetClusterSessionCredentialsOutputDict(TypedDict):
    credentials: NotRequired[CredentialsDict]
    expires_at: NotRequired[RFC3339DateTime]
