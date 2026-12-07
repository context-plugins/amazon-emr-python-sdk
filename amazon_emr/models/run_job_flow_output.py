from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RunJobFlowOutput(SdkBaseModel):
    job_flow_id: Optional[str] = Field(default=UNSET, alias="JobFlowId")
    """A unique identifier for the job flow."""

    cluster_arn: Optional[str] = Field(default=UNSET, alias="ClusterArn")
    """The Amazon Resource Name (ARN) of the cluster."""


class RunJobFlowOutputDict(TypedDict):
    job_flow_id: NotRequired[str]
    cluster_arn: NotRequired[str]
