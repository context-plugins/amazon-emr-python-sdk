from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SessionManagedLoggingConfiguration(SdkBaseModel):
    enabled: Optional[bool] = Field(default=UNSET, alias="Enabled")
    """Whether Amazon EMR-managed logging is enabled for the session."""

    encryption_key_arn: Optional[str] = Field(default=UNSET, alias="EncryptionKeyArn")
    """The Amazon Resource Name (ARN) of the KMS key used to encrypt the managed logs."""


class SessionManagedLoggingConfigurationDict(TypedDict):
    enabled: NotRequired[bool]
    encryption_key_arn: NotRequired[str]
