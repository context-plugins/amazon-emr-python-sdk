from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SessionS3LoggingConfiguration(SdkBaseModel):
    enabled: Optional[bool] = Field(default=UNSET, alias="Enabled")
    """Whether Amazon S3 logging is enabled for the session."""

    log_uri: Optional[str] = Field(default=UNSET, alias="LogUri")
    """The Amazon S3 destination URI where session logs are published."""

    encryption_key_arn: Optional[str] = Field(default=UNSET, alias="EncryptionKeyArn")
    """The Amazon Resource Name (ARN) of the KMS key used to encrypt logs published to Amazon S3."""

    log_types: Optional[dict[str, Any]] = Field(default=UNSET, alias="LogTypes")
    """A map of log component names (for example, SPARK_DRIVER, SPARK_EXECUTOR) to the list of log types to publish for
    that component (for example, stdout, stderr)."""


class SessionS3LoggingConfigurationDict(TypedDict):
    enabled: NotRequired[bool]
    log_uri: NotRequired[str]
    encryption_key_arn: NotRequired[str]
    log_types: NotRequired[dict[str, Any]]
