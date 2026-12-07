from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetClusterSessionCredentialsInput(SdkBaseModel):
    cluster_id: str = Field(alias="ClusterId")
    """The unique identifier of the cluster."""

    execution_role_arn: Optional[str] = Field(default=UNSET, alias="ExecutionRoleArn")
    """The Amazon Resource Name (ARN) of the runtime role for interactive workload submission on the cluster. The
    runtime role can be a cross-account IAM role. The runtime role ARN is a combination of account ID, role name, and
    role type using the following format: arn:partition:service:region:account:resource."""


class GetClusterSessionCredentialsInputDict(TypedDict):
    cluster_id: str
    execution_role_arn: NotRequired[str]
