from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ManagedPersistenceMonitoringConfiguration(SdkBaseModel):
    enabled: Optional[bool] = UNSET
    """Enables managed logging and defaults to true. If set to false, managed logging will be turned off."""

    encryption_key_arn: Optional[str] = Field(default=UNSET, alias="encryptionKeyArn")
    """The KMS key ARN to encrypt the logs stored in managed log persistence."""


class ManagedPersistenceMonitoringConfigurationDict(TypedDict):
    enabled: NotRequired[bool]
    encryption_key_arn: NotRequired[str]
