from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.job_flow_state import JobFlowStateOrStr


class DescribeJobFlowsInput(SdkBaseModel):
    created_after: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedAfter")
    """Return only job flows created after this date and time."""

    created_before: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedBefore")
    """Return only job flows created before this date and time."""

    job_flow_ids: Optional[list[str]] = Field(default=UNSET, alias="JobFlowIds")
    """Return only job flows whose job flow ID is contained in this list."""

    job_flow_states: Optional[list[JobFlowStateOrStr]] = Field(default=UNSET, alias="JobFlowStates")
    """Return only job flows whose state is contained in this list."""


class DescribeJobFlowsInputDict(TypedDict):
    created_after: NotRequired[RFC3339DateTime]
    created_before: NotRequired[RFC3339DateTime]
    job_flow_ids: NotRequired[list[str]]
    job_flow_states: NotRequired[list[JobFlowStateOrStr]]
