from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cloud_watch_monitoring_configuration import (
    CloudWatchMonitoringConfiguration,
    CloudWatchMonitoringConfigurationDict,
)
from .container_log_rotation_configuration import (
    ContainerLogRotationConfiguration,
    ContainerLogRotationConfigurationDict,
)
from .emr_containers_s3_monitoring_configuration import (
    EmrContainersS3MonitoringConfiguration,
    EmrContainersS3MonitoringConfigurationDict,
)
from .enums.persistent_app_ui import PersistentAppUiOrStr
from .managed_logs import ManagedLogs, ManagedLogsDict


class EmrContainersMonitoringConfiguration(SdkBaseModel):
    managed_logs: Optional[ManagedLogs] = Field(default=UNSET, alias="managedLogs")
    persistent_app_ui: Optional[PersistentAppUiOrStr] = Field(default=UNSET, alias="persistentAppUI")
    """Monitoring configurations for the persistent application UI."""

    cloud_watch_monitoring_configuration: Optional[CloudWatchMonitoringConfiguration] = Field(
        default=UNSET, alias="cloudWatchMonitoringConfiguration"
    )
    s3_monitoring_configuration: Optional[EmrContainersS3MonitoringConfiguration] = Field(
        default=UNSET, alias="s3MonitoringConfiguration"
    )
    container_log_rotation_configuration: Optional[ContainerLogRotationConfiguration] = Field(
        default=UNSET, alias="containerLogRotationConfiguration"
    )


class EmrContainersMonitoringConfigurationDict(TypedDict):
    managed_logs: NotRequired[ManagedLogsDict]
    persistent_app_ui: NotRequired[PersistentAppUiOrStr]
    cloud_watch_monitoring_configuration: NotRequired[CloudWatchMonitoringConfigurationDict]
    s3_monitoring_configuration: NotRequired[EmrContainersS3MonitoringConfigurationDict]
    container_log_rotation_configuration: NotRequired[ContainerLogRotationConfigurationDict]
