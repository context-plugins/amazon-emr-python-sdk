from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .job_driver import JobDriver, JobDriverDict
from .parametric_configuration_overrides import ParametricConfigurationOverrides, ParametricConfigurationOverridesDict
from .template_parameter_configuration import TemplateParameterConfiguration, TemplateParameterConfigurationDict


class JobTemplateData(SdkBaseModel):
    execution_role_arn: str = Field(alias="executionRoleArn")
    """The execution role ARN of the job run."""

    release_label: str = Field(alias="releaseLabel")
    """The release version of Amazon EMR."""

    configuration_overrides: Optional[ParametricConfigurationOverrides] = Field(
        default=UNSET, alias="configurationOverrides"
    )
    job_driver: JobDriver = Field(alias="jobDriver")
    parameter_configuration: Optional[dict[str, TemplateParameterConfiguration]] = Field(
        default=UNSET, alias="parameterConfiguration"
    )
    """The configuration of parameters existing in the job template."""

    job_tags: Optional[dict[str, str]] = Field(default=UNSET, alias="jobTags")
    """The tags assigned to jobs started using the job template."""


class JobTemplateDataDict(TypedDict):
    execution_role_arn: str
    release_label: str
    configuration_overrides: NotRequired[ParametricConfigurationOverridesDict]
    job_driver: JobDriverDict
    parameter_configuration: NotRequired[dict[str, TemplateParameterConfigurationDict]]
    job_tags: NotRequired[dict[str, str]]
