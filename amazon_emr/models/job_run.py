from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .configuration_overrides import ConfigurationOverrides, ConfigurationOverridesDict
from .enums.failure_reason_amazon_emr_jobruns_api import FailureReasonAmazonEmrJobrunsApiOrStr
from .enums.state_amazon_emr_jobruns_api import StateAmazonEmrJobrunsApiOrStr
from .job_driver import JobDriver, JobDriverDict
from .retry_policy_configuration import RetryPolicyConfiguration, RetryPolicyConfigurationDict
from .retry_policy_execution import RetryPolicyExecution, RetryPolicyExecutionDict


class JobRun(SdkBaseModel):
    id: Optional[str] = UNSET
    """The ID of the job run."""

    name: Optional[str] = UNSET
    """The name of the job run."""

    virtual_cluster_id: Optional[str] = Field(default=UNSET, alias="virtualClusterId")
    """The ID of the job run's virtual cluster."""

    arn: Optional[str] = UNSET
    """The ARN of job run."""

    state: Optional[StateAmazonEmrJobrunsApiOrStr] = UNSET
    """The state of the job run."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """The client token used to start a job run."""

    execution_role_arn: Optional[str] = Field(default=UNSET, alias="executionRoleArn")
    """The execution role ARN of the job run."""

    release_label: Optional[str] = Field(default=UNSET, alias="releaseLabel")
    """The release version of Amazon EMR."""

    configuration_overrides: Optional[ConfigurationOverrides] = Field(default=UNSET, alias="configurationOverrides")
    job_driver: Optional[JobDriver] = Field(default=UNSET, alias="jobDriver")
    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The date and time when the job run was created."""

    created_by: Optional[str] = Field(default=UNSET, alias="createdBy")
    """The user who created the job run."""

    finished_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="finishedAt")
    """The date and time when the job run has finished."""

    state_details: Optional[str] = Field(default=UNSET, alias="stateDetails")
    """Additional details of the job run state."""

    failure_reason: Optional[FailureReasonAmazonEmrJobrunsApiOrStr] = Field(default=UNSET, alias="failureReason")
    """The reasons why the job run has failed."""

    tags: Optional[dict[str, str]] = UNSET
    """The assigned tags of the job run."""

    retry_policy_configuration: Optional[RetryPolicyConfiguration] = Field(
        default=UNSET, alias="retryPolicyConfiguration"
    )
    retry_policy_execution: Optional[RetryPolicyExecution] = Field(default=UNSET, alias="retryPolicyExecution")


class JobRunDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
    virtual_cluster_id: NotRequired[str]
    arn: NotRequired[str]
    state: NotRequired[StateAmazonEmrJobrunsApiOrStr]
    client_token: NotRequired[str]
    execution_role_arn: NotRequired[str]
    release_label: NotRequired[str]
    configuration_overrides: NotRequired[ConfigurationOverridesDict]
    job_driver: NotRequired[JobDriverDict]
    created_at: NotRequired[RFC3339DateTime]
    created_by: NotRequired[str]
    finished_at: NotRequired[RFC3339DateTime]
    state_details: NotRequired[str]
    failure_reason: NotRequired[FailureReasonAmazonEmrJobrunsApiOrStr]
    tags: NotRequired[dict[str, str]]
    retry_policy_configuration: NotRequired[RetryPolicyConfigurationDict]
    retry_policy_execution: NotRequired[RetryPolicyExecutionDict]
