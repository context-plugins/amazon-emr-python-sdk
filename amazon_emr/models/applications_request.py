from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .auto_start_config import AutoStartConfig, AutoStartConfigDict
from .auto_stop_config import AutoStopConfig, AutoStopConfigDict
from .disk_encryption_configuration import DiskEncryptionConfiguration, DiskEncryptionConfigurationDict
from .emr_serverless_configuration import EmrServerlessConfiguration, EmrServerlessConfigurationDict
from .emr_serverless_monitoring_configuration import (
    EmrServerlessMonitoringConfiguration,
    EmrServerlessMonitoringConfigurationDict,
)
from .emr_serverless_scheduler_configuration import (
    EmrServerlessSchedulerConfiguration,
    EmrServerlessSchedulerConfigurationDict,
)
from .identity_center_configuration_input import IdentityCenterConfigurationInput, IdentityCenterConfigurationInputDict
from .image_configuration_input import ImageConfigurationInput, ImageConfigurationInputDict
from .initial_capacity_config import InitialCapacityConfig, InitialCapacityConfigDict
from .interactive_configuration import InteractiveConfiguration, InteractiveConfigurationDict
from .job_level_cost_allocation_configuration import (
    JobLevelCostAllocationConfiguration,
    JobLevelCostAllocationConfigurationDict,
)
from .maximum_allowed_resources import MaximumAllowedResources, MaximumAllowedResourcesDict
from .network_configuration import NetworkConfiguration, NetworkConfigurationDict
from .worker_type_specification_input import WorkerTypeSpecificationInput, WorkerTypeSpecificationInputDict


class ApplicationsRequest(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of the application."""

    release_label: str = Field(alias="releaseLabel")
    """The Amazon EMR release associated with the application."""

    type_: str = Field(alias="type")
    """The type of application you want to start, such as Spark or Hive."""

    client_token: str = Field(alias="clientToken")
    """The client idempotency token of the application to create. Its value must be unique for each request."""

    initial_capacity: Optional[dict[str, InitialCapacityConfig]] = Field(default=UNSET, alias="initialCapacity")
    """The capacity to initialize when the application is created."""

    maximum_capacity: Optional[MaximumAllowedResources] = Field(default=UNSET, alias="maximumCapacity")
    tags: Optional[dict[str, str]] = UNSET
    """The tags assigned to the application."""

    auto_start_configuration: Optional[AutoStartConfig] = Field(default=UNSET, alias="autoStartConfiguration")
    auto_stop_configuration: Optional[AutoStopConfig] = Field(default=UNSET, alias="autoStopConfiguration")
    network_configuration: Optional[NetworkConfiguration] = Field(default=UNSET, alias="networkConfiguration")
    architecture: Optional[str] = UNSET
    """The CPU architecture of an application."""

    image_configuration: Optional[ImageConfigurationInput] = Field(default=UNSET, alias="imageConfiguration")
    worker_type_specifications: Optional[dict[str, WorkerTypeSpecificationInput]] = Field(
        default=UNSET, alias="workerTypeSpecifications"
    )
    """The key-value pairs that specify worker type to WorkerTypeSpecificationInput. This parameter must contain all
    valid worker types for a Spark or Hive application. Valid worker types include Driver and Executor for Spark
    applications and HiveDriver and TezTask for Hive applications. You can either set image details in this parameter
    for each worker type, or in imageConfiguration for all worker types."""

    runtime_configuration: Optional[list[EmrServerlessConfiguration]] = Field(
        default=UNSET, alias="runtimeConfiguration"
    )
    """The Configuration specifications to use when creating an application. Each configuration consists of a
    classification and properties. This configuration is applied to all the job runs submitted under the application."""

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
    identity_center_configuration: Optional[IdentityCenterConfigurationInput] = Field(
        default=UNSET, alias="identityCenterConfiguration"
    )
    job_level_cost_allocation_configuration: Optional[JobLevelCostAllocationConfiguration] = Field(
        default=UNSET, alias="jobLevelCostAllocationConfiguration"
    )


class ApplicationsRequestDict(TypedDict):
    name: NotRequired[str]
    release_label: str
    type_: str
    client_token: str
    initial_capacity: NotRequired[dict[str, InitialCapacityConfigDict]]
    maximum_capacity: NotRequired[MaximumAllowedResourcesDict]
    tags: NotRequired[dict[str, str]]
    auto_start_configuration: NotRequired[AutoStartConfigDict]
    auto_stop_configuration: NotRequired[AutoStopConfigDict]
    network_configuration: NotRequired[NetworkConfigurationDict]
    architecture: NotRequired[str]
    image_configuration: NotRequired[ImageConfigurationInputDict]
    worker_type_specifications: NotRequired[dict[str, WorkerTypeSpecificationInputDict]]
    runtime_configuration: NotRequired[list[EmrServerlessConfigurationDict]]
    monitoring_configuration: NotRequired[EmrServerlessMonitoringConfigurationDict]
    disk_encryption_configuration: NotRequired[DiskEncryptionConfigurationDict]
    interactive_configuration: NotRequired[InteractiveConfigurationDict]
    scheduler_configuration: NotRequired[EmrServerlessSchedulerConfigurationDict]
    identity_center_configuration: NotRequired[IdentityCenterConfigurationInputDict]
    job_level_cost_allocation_configuration: NotRequired[JobLevelCostAllocationConfigurationDict]
