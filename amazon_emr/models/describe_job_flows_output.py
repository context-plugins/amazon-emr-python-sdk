from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .job_flow_detail import JobFlowDetail, JobFlowDetailDict


class DescribeJobFlowsOutput(SdkBaseModel):
    job_flows: Optional[list[JobFlowDetail]] = Field(default=UNSET, alias="JobFlows")
    """A list of job flows matching the parameters supplied."""


class DescribeJobFlowsOutputDict(TypedDict):
    job_flows: NotRequired[list[JobFlowDetailDict]]
