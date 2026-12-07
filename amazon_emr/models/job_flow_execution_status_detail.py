from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.state_job_flow_execution_status_detail import StateJobFlowExecutionStatusDetailOrStr


class JobFlowExecutionStatusDetail(SdkBaseModel):
    state: StateJobFlowExecutionStatusDetailOrStr = Field(alias="State")
    """The state of the job flow."""

    creation_date_time: RFC3339DateTime = Field(alias="CreationDateTime")
    """The creation date and time of the job flow."""

    start_date_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartDateTime")
    """The start date and time of the job flow."""

    ready_date_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ReadyDateTime")
    """The date and time when the job flow was ready to start running bootstrap actions."""

    end_date_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EndDateTime")
    """The completion date and time of the job flow."""

    last_state_change_reason: Optional[str] = Field(default=UNSET, alias="LastStateChangeReason")
    """Description of the job flow last changed state."""


class JobFlowExecutionStatusDetailDict(TypedDict):
    state: StateJobFlowExecutionStatusDetailOrStr
    creation_date_time: RFC3339DateTime
    start_date_time: NotRequired[RFC3339DateTime]
    ready_date_time: NotRequired[RFC3339DateTime]
    end_date_time: NotRequired[RFC3339DateTime]
    last_state_change_reason: NotRequired[str]
