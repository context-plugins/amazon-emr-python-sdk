from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EmrServerlessS3MonitoringConfiguration(SdkBaseModel):
    log_uri: Optional[str] = Field(default=UNSET, alias="logUri")
    """The Amazon S3 destination URI for log publishing."""

    encryption_key_arn: Optional[str] = Field(default=UNSET, alias="encryptionKeyArn")
    """The KMS key ARN to encrypt the logs published to the given Amazon S3 destination."""


class EmrServerlessS3MonitoringConfigurationDict(TypedDict):
    log_uri: NotRequired[str]
    encryption_key_arn: NotRequired[str]
