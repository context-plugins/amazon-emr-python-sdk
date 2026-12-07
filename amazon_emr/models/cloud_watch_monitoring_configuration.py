from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CloudWatchMonitoringConfiguration(SdkBaseModel):
    log_group_name: str = Field(alias="logGroupName")
    """The name of the log group for log publishing."""

    log_stream_name_prefix: Optional[str] = Field(default=UNSET, alias="logStreamNamePrefix")
    """The specified name prefix for log streams."""


class CloudWatchMonitoringConfigurationDict(TypedDict):
    log_group_name: str
    log_stream_name_prefix: NotRequired[str]
