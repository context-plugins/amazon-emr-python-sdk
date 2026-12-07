from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .parametric_cloud_watch_monitoring_configuration import (
    ParametricCloudWatchMonitoringConfiguration,
    ParametricCloudWatchMonitoringConfigurationDict,
)
from .parametric_s3_monitoring_configuration import (
    ParametricS3MonitoringConfiguration,
    ParametricS3MonitoringConfigurationDict,
)


class ParametricMonitoringConfiguration(SdkBaseModel):
    persistent_app_ui: Optional[str] = Field(default=UNSET, alias="persistentAppUI")
    """Monitoring configurations for the persistent application UI."""

    cloud_watch_monitoring_configuration: Optional[ParametricCloudWatchMonitoringConfiguration] = Field(
        default=UNSET, alias="cloudWatchMonitoringConfiguration"
    )
    s3_monitoring_configuration: Optional[ParametricS3MonitoringConfiguration] = Field(
        default=UNSET, alias="s3MonitoringConfiguration"
    )


class ParametricMonitoringConfigurationDict(TypedDict):
    persistent_app_ui: NotRequired[str]
    cloud_watch_monitoring_configuration: NotRequired[ParametricCloudWatchMonitoringConfigurationDict]
    s3_monitoring_configuration: NotRequired[ParametricS3MonitoringConfigurationDict]
