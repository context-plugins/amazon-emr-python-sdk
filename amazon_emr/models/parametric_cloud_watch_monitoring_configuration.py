from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ParametricCloudWatchMonitoringConfiguration(SdkBaseModel):
    log_group_name: Optional[str] = Field(default=UNSET, alias="logGroupName")
    """The name of the log group for log publishing."""

    log_stream_name_prefix: Optional[str] = Field(default=UNSET, alias="logStreamNamePrefix")
    """The specified name prefix for log streams."""


class ParametricCloudWatchMonitoringConfigurationDict(TypedDict):
    log_group_name: NotRequired[str]
    log_stream_name_prefix: NotRequired[str]
