from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SessionCloudWatchLoggingConfiguration(SdkBaseModel):
    enabled: Optional[bool] = Field(default=UNSET, alias="Enabled")
    """Whether CloudWatch Logs is enabled for the session."""

    log_group: Optional[str] = Field(default=UNSET, alias="LogGroup")
    """The name of the log group where session logs are published."""

    log_stream_name_prefix: Optional[str] = Field(default=UNSET, alias="LogStreamNamePrefix")
    """The prefix applied to the log stream name where session logs are published."""

    encryption_key_arn: Optional[str] = Field(default=UNSET, alias="EncryptionKeyArn")
    """The Amazon Resource Name (ARN) of the KMS key used to encrypt the logs published to CloudWatch Logs."""

    log_types: Optional[dict[str, Any]] = Field(default=UNSET, alias="LogTypes")
    """A map of log component names (for example, SPARK_DRIVER, SPARK_EXECUTOR) to the list of log types to publish for
    that component (for example, stdout, stderr)."""


class SessionCloudWatchLoggingConfigurationDict(TypedDict):
    enabled: NotRequired[bool]
    log_group: NotRequired[str]
    log_stream_name_prefix: NotRequired[str]
    encryption_key_arn: NotRequired[str]
    log_types: NotRequired[dict[str, Any]]
