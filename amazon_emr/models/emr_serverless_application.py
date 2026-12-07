from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .auto_start_config import AutoStartConfig, AutoStartConfigDict
from .auto_stop_config import AutoStopConfig, AutoStopConfigDict
from .disk_encryption_configuration import DiskEncryptionConfiguration, DiskEncryptionConfigurationDict
from .emr_serverless_configuration import EmrServerlessConfiguration, EmrServerlessConfigurationDict
from .emr_serverless_identity_center_configuration import (
    EmrServerlessIdentityCenterConfiguration,
    EmrServerlessIdentityCenterConfigurationDict,
)
from .emr_serverless_monitoring_configuration import (
    EmrServerlessMonitoringConfiguration,
    EmrServerlessMonitoringConfigurationDict,
)
from .emr_serverless_scheduler_configuration import (
    EmrServerlessSchedulerConfiguration,
    EmrServerlessSchedulerConfigurationDict,
)
from .image_configuration import ImageConfiguration, ImageConfigurationDict
from .initial_capacity_config import InitialCapacityConfig, InitialCapacityConfigDict
from .interactive_configuration import InteractiveConfiguration, InteractiveConfigurationDict
from .job_level_cost_allocation_configuration import (
    JobLevelCostAllocationConfiguration,
    JobLevelCostAllocationConfigurationDict,
)
from .maximum_allowed_resources import MaximumAllowedResources, MaximumAllowedResourcesDict
from .network_configuration import NetworkConfiguration, NetworkConfigurationDict
from .worker_type_specification import WorkerTypeSpecification, WorkerTypeSpecificationDict


class EmrServerlessApplication(SdkBaseModel):
    application_id: str = Field(alias="applicationId")
    """The ID of the application."""

    name: Optional[str] = UNSET
    """The name of the application."""

    arn: str
    """The ARN of the application."""

    release_label: str = Field(alias="releaseLabel")
    """The Amazon EMR release associated with the application."""

    type_: str = Field(alias="type")
    """The type of application, such as Spark or Hive."""

    state: str
    """The state of the application."""

    state_details: Optional[str] = Field(default=UNSET, alias="stateDetails")
    """The state details of the application."""

    initial_capacity: Optional[dict[str, InitialCapacityConfig]] = Field(default=UNSET, alias="initialCapacity")
    """The initial capacity of the application."""

    maximum_capacity: Optional[MaximumAllowedResources] = Field(default=UNSET, alias="maximumCapacity")
    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The date and time when the application run was created."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The date and time when the application run was last updated."""

    tags: Optional[dict[str, str]] = UNSET
    """The tags assigned to the application."""

    auto_start_configuration: Optional[AutoStartConfig] = Field(default=UNSET, alias="autoStartConfiguration")
    auto_stop_configuration: Optional[AutoStopConfig] = Field(default=UNSET, alias="autoStopConfiguration")
    network_configuration: Optional[NetworkConfiguration] = Field(default=UNSET, alias="networkConfiguration")
    architecture: Optional[str] = UNSET
    """The CPU architecture of an application."""

    image_configuration: Optional[ImageConfiguration] = Field(default=UNSET, alias="imageConfiguration")
    worker_type_specifications: Optional[dict[str, WorkerTypeSpecification]] = Field(
        default=UNSET, alias="workerTypeSpecifications"
    )
    """The specification applied to each worker type."""

    runtime_configuration: Optional[list[EmrServerlessConfiguration]] = Field(
        default=UNSET, alias="runtimeConfiguration"
    )
    """The Configuration specifications of an application. Each configuration consists of a classification and
    properties. You use this parameter when creating or updating an application. To see the runtimeConfiguration object
    of an application, run the GetApplication API operation."""

    monitoring_configuration: Optional[EmrServerlessMonitoringConfiguration] = Field(
        default=UNSET, alias="monitoringConfiguration"
    )
    disk_encryption_configuration: Optional[DiskEncryptionConfiguration] = Field(
        default=UNSET, alias="diskEncryptionConfiguration"
    )
    interactive_configuration: Optional[InteractiveConfiguration] = Field(
        default=UNSET, alias="interactiveConfiguration"
    )
    scheduler_configuration: Optional[EmrServerlessSchedulerConfiguration] = Field(
        default=UNSET, alias="schedulerConfiguration"
    )
    identity_center_configuration: Optional[EmrServerlessIdentityCenterConfiguration] = Field(
        default=UNSET, alias="identityCenterConfiguration"
    )
    job_level_cost_allocation_configuration: Optional[JobLevelCostAllocationConfiguration] = Field(
        default=UNSET, alias="jobLevelCostAllocationConfiguration"
    )


class EmrServerlessApplicationDict(TypedDict):
    application_id: str
    name: NotRequired[str]
    arn: str
    release_label: str
    type_: str
    state: str
    state_details: NotRequired[str]
    initial_capacity: NotRequired[dict[str, InitialCapacityConfigDict]]
    maximum_capacity: NotRequired[MaximumAllowedResourcesDict]
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    tags: NotRequired[dict[str, str]]
    auto_start_configuration: NotRequired[AutoStartConfigDict]
    auto_stop_configuration: NotRequired[AutoStopConfigDict]
    network_configuration: NotRequired[NetworkConfigurationDict]
    architecture: NotRequired[str]
    image_configuration: NotRequired[ImageConfigurationDict]
    worker_type_specifications: NotRequired[dict[str, WorkerTypeSpecificationDict]]
    runtime_configuration: NotRequired[list[EmrServerlessConfigurationDict]]
    monitoring_configuration: NotRequired[EmrServerlessMonitoringConfigurationDict]
    disk_encryption_configuration: NotRequired[DiskEncryptionConfigurationDict]
    interactive_configuration: NotRequired[InteractiveConfigurationDict]
    scheduler_configuration: NotRequired[EmrServerlessSchedulerConfigurationDict]
    identity_center_configuration: NotRequired[EmrServerlessIdentityCenterConfigurationDict]
    job_level_cost_allocation_configuration: NotRequired[JobLevelCostAllocationConfigurationDict]
