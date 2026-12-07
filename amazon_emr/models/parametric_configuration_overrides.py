from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .emr_containers_configuration import EmrContainersConfiguration, EmrContainersConfigurationDict
from .parametric_monitoring_configuration import (
    ParametricMonitoringConfiguration,
    ParametricMonitoringConfigurationDict,
)


class ParametricConfigurationOverrides(SdkBaseModel):
    application_configuration: Optional[list[EmrContainersConfiguration]] = Field(
        default=UNSET, alias="applicationConfiguration"
    )
    """The configurations for the application running by the job run."""

    monitoring_configuration: Optional[ParametricMonitoringConfiguration] = Field(
        default=UNSET, alias="monitoringConfiguration"
    )


class ParametricConfigurationOverridesDict(TypedDict):
    application_configuration: NotRequired[list[EmrContainersConfigurationDict]]
    monitoring_configuration: NotRequired[ParametricMonitoringConfigurationDict]
