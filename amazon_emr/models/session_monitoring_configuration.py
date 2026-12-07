from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .session_cloud_watch_logging_configuration import (
    SessionCloudWatchLoggingConfiguration,
    SessionCloudWatchLoggingConfigurationDict,
)
from .session_managed_logging_configuration import (
    SessionManagedLoggingConfiguration,
    SessionManagedLoggingConfigurationDict,
)
from .session_s3_logging_configuration import SessionS3LoggingConfiguration, SessionS3LoggingConfigurationDict


class SessionMonitoringConfiguration(SdkBaseModel):
    cloud_watch_logging_configuration: Optional[SessionCloudWatchLoggingConfiguration] = Field(
        default=UNSET, alias="CloudWatchLoggingConfiguration"
    )
    managed_logging_configuration: Optional[SessionManagedLoggingConfiguration] = Field(
        default=UNSET, alias="ManagedLoggingConfiguration"
    )
    s3_logging_configuration: Optional[SessionS3LoggingConfiguration] = Field(
        default=UNSET, alias="S3LoggingConfiguration"
    )


class SessionMonitoringConfigurationDict(TypedDict):
    cloud_watch_logging_configuration: NotRequired[SessionCloudWatchLoggingConfigurationDict]
    managed_logging_configuration: NotRequired[SessionManagedLoggingConfigurationDict]
    s3_logging_configuration: NotRequired[SessionS3LoggingConfigurationDict]
