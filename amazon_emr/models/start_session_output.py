from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.state_start_session_output import StateStartSessionOutputOrStr


class StartSessionOutput(SdkBaseModel):
    id: str = Field(alias="Id")
    """The output contains the ID of the session."""

    cluster_id: Optional[str] = Field(default=UNSET, alias="ClusterId")
    """The ID of the cluster that the session was started on."""

    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The output contains the ARN of the session."""

    account_id: Optional[str] = Field(default=UNSET, alias="AccountId")
    """The Amazon Web Services account ID that owns the session."""

    state: Optional[StateStartSessionOutputOrStr] = Field(default=UNSET, alias="State")
    """The state of the session at the time the request returned. When a session is first created, it enters the
    SUBMITTED state."""


class StartSessionOutputDict(TypedDict):
    id: str
    cluster_id: NotRequired[str]
    arn: NotRequired[str]
    account_id: NotRequired[str]
    state: NotRequired[StateStartSessionOutputOrStr]
