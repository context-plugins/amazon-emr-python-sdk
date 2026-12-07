from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.state_step_execution_status_detail import StateStepExecutionStatusDetailOrStr


class StepExecutionStatusDetail(SdkBaseModel):
    state: StateStepExecutionStatusDetailOrStr = Field(alias="State")
    """The state of the step."""

    creation_date_time: RFC3339DateTime = Field(alias="CreationDateTime")
    """The creation date and time of the step."""

    start_date_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartDateTime")
    """The start date and time of the step."""

    end_date_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EndDateTime")
    """The completion date and time of the step."""

    last_state_change_reason: Optional[str] = Field(default=UNSET, alias="LastStateChangeReason")
    """A description of the step's current state."""


class StepExecutionStatusDetailDict(TypedDict):
    state: StateStepExecutionStatusDetailOrStr
    creation_date_time: RFC3339DateTime
    start_date_time: NotRequired[RFC3339DateTime]
    end_date_time: NotRequired[RFC3339DateTime]
    last_state_change_reason: NotRequired[str]
