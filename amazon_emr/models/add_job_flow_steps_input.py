from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .step_config import StepConfig, StepConfigDict


class AddJobFlowStepsInput(SdkBaseModel):
    job_flow_id: str = Field(alias="JobFlowId")
    """A string that uniquely identifies the job flow. This identifier is returned by RunJobFlow and can also be
    obtained from ListClusters."""

    steps: list[StepConfig] = Field(alias="Steps")
    """A list of StepConfig to be executed by the job flow."""

    execution_role_arn: Optional[str] = Field(default=UNSET, alias="ExecutionRoleArn")
    """The Amazon Resource Name (ARN) of the runtime role for a step on the cluster. The runtime role can be a
    cross-account IAM role. The runtime role ARN is a combination of account ID, role name, and role type using the
    following format: arn:partition:service:region:account:resource. For example, arn:aws:IAM::1234567890:role/ReadOnly
    is a correctly formatted runtime role ARN."""


class AddJobFlowStepsInputDict(TypedDict):
    job_flow_id: str
    steps: list[StepConfigDict]
    execution_role_arn: NotRequired[str]
