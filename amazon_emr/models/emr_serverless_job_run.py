from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .emr_serverless_configuration_overrides import (
    EmrServerlessConfigurationOverrides,
    EmrServerlessConfigurationOverridesDict,
)
from .emr_serverless_job_driver import EmrServerlessJobDriver, EmrServerlessJobDriverDict
from .image_configuration import ImageConfiguration, ImageConfigurationDict
from .job_run_execution_iam_policy import JobRunExecutionIamPolicy, JobRunExecutionIamPolicyDict
from .network_configuration import NetworkConfiguration, NetworkConfigurationDict
from .resource_utilization import ResourceUtilization, ResourceUtilizationDict
from .retry_policy import RetryPolicy, RetryPolicyDict
from .total_resource_utilization import TotalResourceUtilization, TotalResourceUtilizationDict
from .worker_type_specification import WorkerTypeSpecification, WorkerTypeSpecificationDict


class EmrServerlessJobRun(SdkBaseModel):
    application_id: str = Field(alias="applicationId")
    """The ID of the application the job is running on."""

    job_run_id: str = Field(alias="jobRunId")
    """The ID of the job run."""

    name: Optional[str] = UNSET
    """The optional job run name. This doesn't have to be unique."""

    arn: str
    """The execution role ARN of the job run."""

    created_by: str = Field(alias="createdBy")
    """The user who created the job run."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The date and time when the job run was created."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The date and time when the job run was updated."""

    execution_role: str = Field(alias="executionRole")
    """The execution role ARN of the job run."""

    execution_iam_policy: Optional[JobRunExecutionIamPolicy] = Field(default=UNSET, alias="executionIamPolicy")
    state: str
    """The state of the job run."""

    state_details: str = Field(alias="stateDetails")
    """The state details of the job run."""

    release_label: str = Field(alias="releaseLabel")
    """The Amazon EMR release associated with the application your job is running on."""

    configuration_overrides: Optional[EmrServerlessConfigurationOverrides] = Field(
        default=UNSET, alias="configurationOverrides"
    )
    job_driver: EmrServerlessJobDriver = Field(alias="jobDriver")
    """Exactly one member is set."""

    tags: Optional[dict[str, str]] = UNSET
    """The tags assigned to the job run."""

    total_resource_utilization: Optional[TotalResourceUtilization] = Field(
        default=UNSET, alias="totalResourceUtilization"
    )
    network_configuration: Optional[NetworkConfiguration] = Field(default=UNSET, alias="networkConfiguration")
    total_execution_duration_seconds: Optional[int] = Field(default=UNSET, alias="totalExecutionDurationSeconds")
    """The job run total execution duration in seconds. This field is only available for job runs in a COMPLETED,
    FAILED, or CANCELLED state."""

    execution_timeout_minutes: Optional[int] = Field(default=UNSET, alias="executionTimeoutMinutes")
    """Returns the job run timeout value from the StartJobRun call. If you didn't specify a timeout, this value defaults
    to 720 minutes. For BATCH mode job runs, the maximum value is 10080 minutes (7 days) starting with Amazon EMR
    release 7.11."""

    billed_resource_utilization: Optional[ResourceUtilization] = Field(default=UNSET, alias="billedResourceUtilization")
    mode: Optional[str] = UNSET
    """The mode of the job run."""

    retry_policy: Optional[RetryPolicy] = Field(default=UNSET, alias="retryPolicy")
    attempt: Optional[int] = UNSET
    """The attempt of the job run."""

    attempt_created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="attemptCreatedAt")
    """The date and time of when the job run attempt was created."""

    attempt_updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="attemptUpdatedAt")
    """The date and time of when the job run attempt was last updated."""

    started_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="startedAt")
    """The date and time when the job moved to the RUNNING state."""

    ended_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="endedAt")
    """The date and time when the job was terminated."""

    queued_duration_milliseconds: Optional[int] = Field(default=UNSET, alias="queuedDurationMilliseconds")
    """The total time for a job in the QUEUED state in milliseconds."""

    image_configuration: Optional[ImageConfiguration] = Field(default=UNSET, alias="imageConfiguration")
    worker_type_specifications: Optional[dict[str, WorkerTypeSpecification]] = Field(
        default=UNSET, alias="workerTypeSpecifications"
    )
    """The specification applied to each worker type. Includes the JobRun-level ImageConfiguration when the
    applicationLevelDigestResolution is false for the application."""


class EmrServerlessJobRunDict(TypedDict):
    application_id: str
    job_run_id: str
    name: NotRequired[str]
    arn: str
    created_by: str
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    execution_role: str
    execution_iam_policy: NotRequired[JobRunExecutionIamPolicyDict]
    state: str
    state_details: str
    release_label: str
    configuration_overrides: NotRequired[EmrServerlessConfigurationOverridesDict]
    job_driver: EmrServerlessJobDriverDict
    tags: NotRequired[dict[str, str]]
    total_resource_utilization: NotRequired[TotalResourceUtilizationDict]
    network_configuration: NotRequired[NetworkConfigurationDict]
    total_execution_duration_seconds: NotRequired[int]
    execution_timeout_minutes: NotRequired[int]
    billed_resource_utilization: NotRequired[ResourceUtilizationDict]
    mode: NotRequired[str]
    retry_policy: NotRequired[RetryPolicyDict]
    attempt: NotRequired[int]
    attempt_created_at: NotRequired[RFC3339DateTime]
    attempt_updated_at: NotRequired[RFC3339DateTime]
    started_at: NotRequired[RFC3339DateTime]
    ended_at: NotRequired[RFC3339DateTime]
    queued_duration_milliseconds: NotRequired[int]
    image_configuration: NotRequired[ImageConfigurationDict]
    worker_type_specifications: NotRequired[dict[str, WorkerTypeSpecificationDict]]
