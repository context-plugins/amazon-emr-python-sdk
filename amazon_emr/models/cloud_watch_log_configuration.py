from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CloudWatchLogConfiguration(SdkBaseModel):
    enabled: bool = Field(alias="Enabled")
    """Specifies if CloudWatch logging is enabled."""

    log_group_name: Optional[str] = Field(default=UNSET, alias="LogGroupName")
    """The name of the CloudWatch log group where logs are published."""

    log_stream_name_prefix: Optional[str] = Field(default=UNSET, alias="LogStreamNamePrefix")
    """The prefix of the log stream name."""

    encryption_key_arn: Optional[str] = Field(default=UNSET, alias="EncryptionKeyArn")
    """The ARN of the encryption key used to encrypt the logs."""

    log_types: Optional[dict[str, Any]] = Field(default=UNSET, alias="LogTypes")
    """A map of log types to file names for publishing logs to the standard output or standard error streams for
    CloudWatch. Valid log types include STEP_LOGS, SPARK_DRIVER, and SPARK_EXECUTOR. Valid file names for each type
    include STDOUT and STDERR."""


class CloudWatchLogConfigurationDict(TypedDict):
    enabled: bool
    log_group_name: NotRequired[str]
    log_stream_name_prefix: NotRequired[str]
    encryption_key_arn: NotRequired[str]
    log_types: NotRequired[dict[str, Any]]
