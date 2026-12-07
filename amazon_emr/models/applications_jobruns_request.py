from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .emr_serverless_configuration_overrides import (
    EmrServerlessConfigurationOverrides,
    EmrServerlessConfigurationOverridesDict,
)
from .emr_serverless_job_driver import EmrServerlessJobDriver, EmrServerlessJobDriverDict
from .job_run_execution_iam_policy import JobRunExecutionIamPolicy, JobRunExecutionIamPolicyDict
from .retry_policy import RetryPolicy, RetryPolicyDict


class ApplicationsJobrunsRequest(SdkBaseModel):
    client_token: str = Field(alias="clientToken")
    """The client idempotency token of the job run to start. Its value must be unique for each request."""

    execution_role_arn: str = Field(alias="executionRoleArn")
    """The execution role ARN for the job run."""

    execution_iam_policy: Optional[JobRunExecutionIamPolicy] = Field(default=UNSET, alias="executionIamPolicy")
    job_driver: Optional[EmrServerlessJobDriver] = Field(default=UNSET, alias="jobDriver")
    """Exactly one member is set."""

    configuration_overrides: Optional[EmrServerlessConfigurationOverrides] = Field(
        default=UNSET, alias="configurationOverrides"
    )
    tags: Optional[dict[str, str]] = UNSET
    """The tags assigned to the job run."""

    execution_timeout_minutes: Optional[int] = Field(default=UNSET, alias="executionTimeoutMinutes")
    """The maximum duration, in minutes, for the job run. If the job run exceeds this duration, Amazon EMR Serverless
    cancels it automatically. For BATCH mode job runs, the maximum value is 10080 minutes (7 days) starting with Amazon
    EMR release 7.11. Setting a value of 0 to disable the timeout is no longer supported for BATCH mode job runs."""

    name: Optional[str] = UNSET
    """The optional job run name. This doesn't have to be unique."""

    mode: Optional[str] = UNSET
    """The mode of the job run when it starts."""

    retry_policy: Optional[RetryPolicy] = Field(default=UNSET, alias="retryPolicy")


class ApplicationsJobrunsRequestDict(TypedDict):
    client_token: str
    execution_role_arn: str
    execution_iam_policy: NotRequired[JobRunExecutionIamPolicyDict]
    job_driver: NotRequired[EmrServerlessJobDriverDict]
    configuration_overrides: NotRequired[EmrServerlessConfigurationOverridesDict]
    tags: NotRequired[dict[str, str]]
    execution_timeout_minutes: NotRequired[int]
    name: NotRequired[str]
    mode: NotRequired[str]
    retry_policy: NotRequired[RetryPolicyDict]
