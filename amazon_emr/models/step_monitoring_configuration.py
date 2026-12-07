from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .s3_monitoring_configuration import S3MonitoringConfiguration, S3MonitoringConfigurationDict


class StepMonitoringConfiguration(SdkBaseModel):
    s3_monitoring_configuration: Optional[S3MonitoringConfiguration] = Field(
        default=UNSET, alias="S3MonitoringConfiguration"
    )


class StepMonitoringConfigurationDict(TypedDict):
    s3_monitoring_configuration: NotRequired[S3MonitoringConfigurationDict]
