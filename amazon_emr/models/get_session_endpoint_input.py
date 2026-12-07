from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetSessionEndpointInput(SdkBaseModel):
    cluster_id: str = Field(alias="ClusterId")
    """The ID of the cluster that the session belongs to."""

    session_id: str = Field(alias="SessionId")
    """The ID of the session."""


class GetSessionEndpointInputDict(TypedDict):
    cluster_id: str
    session_id: str
