from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SetKeepJobFlowAliveWhenNoStepsInput(SdkBaseModel):
    job_flow_ids: list[str] = Field(alias="JobFlowIds")
    """A list of strings that uniquely identify the clusters to protect. This identifier is returned by RunJobFlow and
    can also be obtained from DescribeJobFlows."""

    keep_job_flow_alive_when_no_steps: bool = Field(alias="KeepJobFlowAliveWhenNoSteps")
    """A Boolean that indicates whether to terminate the cluster after all steps are executed."""


class SetKeepJobFlowAliveWhenNoStepsInputDict(TypedDict):
    job_flow_ids: list[str]
    keep_job_flow_alive_when_no_steps: bool
