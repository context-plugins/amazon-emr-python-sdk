from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cloud_watch_log_configuration import CloudWatchLogConfiguration, CloudWatchLogConfigurationDict
from .s3_logging_configuration import S3LoggingConfiguration, S3LoggingConfigurationDict


class MonitoringConfiguration(SdkBaseModel):
    cloud_watch_log_configuration: Optional[CloudWatchLogConfiguration] = Field(
        default=UNSET, alias="CloudWatchLogConfiguration"
    )
    s3_logging_configuration: Optional[S3LoggingConfiguration] = Field(default=UNSET, alias="S3LoggingConfiguration")


class MonitoringConfigurationDict(TypedDict):
    cloud_watch_log_configuration: NotRequired[CloudWatchLogConfigurationDict]
    s3_logging_configuration: NotRequired[S3LoggingConfigurationDict]
