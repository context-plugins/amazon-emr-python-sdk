from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SetTerminationProtectionInput(SdkBaseModel):
    job_flow_ids: list[str] = Field(alias="JobFlowIds")
    """A list of strings that uniquely identify the clusters to protect. This identifier is returned by RunJobFlow and
    can also be obtained from DescribeJobFlows ."""

    termination_protected: bool = Field(alias="TerminationProtected")
    """A Boolean that indicates whether to protect the cluster and prevent the Amazon EC2 instances in the cluster from
    shutting down due to API calls, user intervention, or job-flow error."""


class SetTerminationProtectionInputDict(TypedDict):
    job_flow_ids: list[str]
    termination_protected: bool
