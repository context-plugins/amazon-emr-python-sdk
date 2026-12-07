from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EmrContainersS3MonitoringConfiguration(SdkBaseModel):
    log_uri: str = Field(alias="logUri")
    """Amazon S3 destination URI for log publishing."""

    encryption_key_arn: Optional[str] = Field(default=UNSET, alias="encryptionKeyArn")
    """The Amazon Resource Name (ARN) of the encryption key for logs."""


class EmrContainersS3MonitoringConfigurationDict(TypedDict):
    log_uri: str
    encryption_key_arn: NotRequired[str]
