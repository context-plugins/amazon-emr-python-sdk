from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .emr_containers_configuration import EmrContainersConfiguration, EmrContainersConfigurationDict
from .emr_containers_monitoring_configuration import (
    EmrContainersMonitoringConfiguration,
    EmrContainersMonitoringConfigurationDict,
)


class ConfigurationOverrides(SdkBaseModel):
    application_configuration: Optional[list[EmrContainersConfiguration]] = Field(
        default=UNSET, alias="applicationConfiguration"
    )
    """The configurations for the application running by the job run."""

    monitoring_configuration: Optional[EmrContainersMonitoringConfiguration] = Field(
        default=UNSET, alias="monitoringConfiguration"
    )


class ConfigurationOverridesDict(TypedDict):
    application_configuration: NotRequired[list[EmrContainersConfigurationDict]]
    monitoring_configuration: NotRequired[EmrContainersMonitoringConfigurationDict]
