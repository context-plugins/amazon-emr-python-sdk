from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .configuration_overrides import ConfigurationOverrides, ConfigurationOverridesDict
from .job_driver import JobDriver, JobDriverDict
from .retry_policy_configuration import RetryPolicyConfiguration, RetryPolicyConfigurationDict


class VirtualclustersJobrunsRequest(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of the job run."""

    client_token: str = Field(alias="clientToken")
    """The client idempotency token of the job run request."""

    execution_role_arn: Optional[str] = Field(default=UNSET, alias="executionRoleArn")
    """The execution role ARN for the job run."""

    release_label: Optional[str] = Field(default=UNSET, alias="releaseLabel")
    """The Amazon EMR release version to use for the job run."""

    job_driver: Optional[JobDriver] = Field(default=UNSET, alias="jobDriver")
    configuration_overrides: Optional[ConfigurationOverrides] = Field(default=UNSET, alias="configurationOverrides")
    tags: Optional[dict[str, str]] = UNSET
    """The tags assigned to job runs."""

    job_template_id: Optional[str] = Field(default=UNSET, alias="jobTemplateId")
    """The job template ID to be used to start the job run."""

    job_template_parameters: Optional[dict[str, str]] = Field(default=UNSET, alias="jobTemplateParameters")
    """The values of job template parameters to start a job run."""

    retry_policy_configuration: Optional[RetryPolicyConfiguration] = Field(
        default=UNSET, alias="retryPolicyConfiguration"
    )


class VirtualclustersJobrunsRequestDict(TypedDict):
    name: NotRequired[str]
    client_token: str
    execution_role_arn: NotRequired[str]
    release_label: NotRequired[str]
    job_driver: NotRequired[JobDriverDict]
    configuration_overrides: NotRequired[ConfigurationOverridesDict]
    tags: NotRequired[dict[str, str]]
    job_template_id: NotRequired[str]
    job_template_parameters: NotRequired[dict[str, str]]
    retry_policy_configuration: NotRequired[RetryPolicyConfigurationDict]
