from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class VirtualclustersEndpointsCredentialsRequest(SdkBaseModel):
    execution_role_arn: str = Field(alias="executionRoleArn")
    """The IAM Execution Role ARN that will be used by the job run."""

    credential_type: str = Field(alias="credentialType")
    """Type of the token requested. Currently supported and default value of this field is “TOKEN.”"""

    duration_in_seconds: Optional[int] = Field(default=UNSET, alias="durationInSeconds")
    """Duration in seconds for which the session token is valid. The default duration is 15 minutes and the maximum is
    12 hours."""

    log_context: Optional[str] = Field(default=UNSET, alias="logContext")
    """String identifier used to separate sections of the execution logs uploaded to S3."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """The client idempotency token of the job run request."""


class VirtualclustersEndpointsCredentialsRequestDict(TypedDict):
    execution_role_arn: str
    credential_type: str
    duration_in_seconds: NotRequired[int]
    log_context: NotRequired[str]
    client_token: NotRequired[str]
