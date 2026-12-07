from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SetUnhealthyNodeReplacementInput(SdkBaseModel):
    job_flow_ids: list[str] = Field(alias="JobFlowIds")
    """The list of strings that uniquely identify the clusters for which to turn on unhealthy node replacement. You can
    get these identifiers by running the RunJobFlow or the DescribeJobFlows operations."""

    unhealthy_node_replacement: bool = Field(alias="UnhealthyNodeReplacement")
    """Indicates whether to turn on or turn off graceful unhealthy node replacement."""


class SetUnhealthyNodeReplacementInputDict(TypedDict):
    job_flow_ids: list[str]
    unhealthy_node_replacement: bool
