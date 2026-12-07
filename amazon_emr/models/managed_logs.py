from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.allow_aws_to_retain_logs import AllowAwsToRetainLogsOrStr


class ManagedLogs(SdkBaseModel):
    allow_aws_to_retain_logs: Optional[AllowAwsToRetainLogsOrStr] = Field(default=UNSET, alias="allowAWSToRetainLogs")
    """Determines whether Amazon Web Services can retain logs."""

    encryption_key_arn: Optional[str] = Field(default=UNSET, alias="encryptionKeyArn")
    """The Amazon resource name (ARN) of the encryption key for logs."""


class ManagedLogsDict(TypedDict):
    allow_aws_to_retain_logs: NotRequired[AllowAwsToRetainLogsOrStr]
    encryption_key_arn: NotRequired[str]
