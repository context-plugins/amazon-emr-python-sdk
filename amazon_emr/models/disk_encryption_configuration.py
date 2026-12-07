from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DiskEncryptionConfiguration(SdkBaseModel):
    encryption_context: Optional[dict[str, str]] = Field(default=UNSET, alias="encryptionContext")
    """Specifies the optional encryption context that will be used when encrypting the data. An encryption context is a
    collection of non-secret key-value pairs that represent additional authenticated data."""

    encryption_key_arn: Optional[str] = Field(default=UNSET, alias="encryptionKeyArn")
    """The KMS key ARN to encrypt local disks."""


class DiskEncryptionConfigurationDict(TypedDict):
    encryption_context: NotRequired[dict[str, str]]
    encryption_key_arn: NotRequired[str]
