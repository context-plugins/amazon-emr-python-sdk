from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CloudWatchLoggingConfiguration(SdkBaseModel):
    enabled: bool
    """Enables CloudWatch logging."""

    log_group_name: Optional[str] = Field(default=UNSET, alias="logGroupName")
    """The name of the log group in Amazon CloudWatch Logs where you want to publish your logs."""

    log_stream_name_prefix: Optional[str] = Field(default=UNSET, alias="logStreamNamePrefix")
    """Prefix for the CloudWatch log stream name."""

    encryption_key_arn: Optional[str] = Field(default=UNSET, alias="encryptionKeyArn")
    """The Key Management Service (KMS) key ARN to encrypt the logs that you store in CloudWatch Logs."""

    log_types: Optional[dict[str, Any]] = Field(default=UNSET, alias="logTypes")
    """The types of logs that you want to publish to CloudWatch. If you don't specify any log types, driver STDOUT and
    STDERR logs will be published to CloudWatch Logs by default. For more information including the supported worker
    types for Hive and Spark, see Logging for EMR Serverless with CloudWatch. Key Valid Values: SPARK_DRIVER,
    SPARK_EXECUTOR, HIVE_DRIVER, TEZ_TASK Array Members Valid Values: STDOUT, STDERR, HIVE_LOG, TEZ_AM, SYSTEM_LOGS"""


class CloudWatchLoggingConfigurationDict(TypedDict):
    enabled: bool
    log_group_name: NotRequired[str]
    log_stream_name_prefix: NotRequired[str]
    encryption_key_arn: NotRequired[str]
    log_types: NotRequired[dict[str, Any]]
