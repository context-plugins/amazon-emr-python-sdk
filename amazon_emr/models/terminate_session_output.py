from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.state_terminate_session_output import StateTerminateSessionOutputOrStr


class TerminateSessionOutput(SdkBaseModel):
    cluster_id: str = Field(alias="ClusterId")
    """The ID of the cluster that the session belonged to."""

    session_id: str = Field(alias="SessionId")
    """The ID of the terminated session."""

    state: StateTerminateSessionOutputOrStr = Field(alias="State")
    """The state of the session after the terminate request has been accepted."""


class TerminateSessionOutputDict(TypedDict):
    cluster_id: str
    session_id: str
    state: StateTerminateSessionOutputOrStr
