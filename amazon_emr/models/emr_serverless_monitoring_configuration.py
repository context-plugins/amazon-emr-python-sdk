from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cloud_watch_logging_configuration import CloudWatchLoggingConfiguration, CloudWatchLoggingConfigurationDict
from .emr_serverless_s3_monitoring_configuration import (
    EmrServerlessS3MonitoringConfiguration,
    EmrServerlessS3MonitoringConfigurationDict,
)
from .managed_persistence_monitoring_configuration import (
    ManagedPersistenceMonitoringConfiguration,
    ManagedPersistenceMonitoringConfigurationDict,
)
from .prometheus_monitoring_configuration import (
    PrometheusMonitoringConfiguration,
    PrometheusMonitoringConfigurationDict,
)


class EmrServerlessMonitoringConfiguration(SdkBaseModel):
    s3_monitoring_configuration: Optional[EmrServerlessS3MonitoringConfiguration] = Field(
        default=UNSET, alias="s3MonitoringConfiguration"
    )
    managed_persistence_monitoring_configuration: Optional[ManagedPersistenceMonitoringConfiguration] = Field(
        default=UNSET, alias="managedPersistenceMonitoringConfiguration"
    )
    cloud_watch_logging_configuration: Optional[CloudWatchLoggingConfiguration] = Field(
        default=UNSET, alias="cloudWatchLoggingConfiguration"
    )
    prometheus_monitoring_configuration: Optional[PrometheusMonitoringConfiguration] = Field(
        default=UNSET, alias="prometheusMonitoringConfiguration"
    )


class EmrServerlessMonitoringConfigurationDict(TypedDict):
    s3_monitoring_configuration: NotRequired[EmrServerlessS3MonitoringConfigurationDict]
    managed_persistence_monitoring_configuration: NotRequired[ManagedPersistenceMonitoringConfigurationDict]
    cloud_watch_logging_configuration: NotRequired[CloudWatchLoggingConfigurationDict]
    prometheus_monitoring_configuration: NotRequired[PrometheusMonitoringConfigurationDict]
