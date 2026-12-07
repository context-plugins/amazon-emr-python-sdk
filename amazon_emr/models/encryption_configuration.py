from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .in_transit_encryption_configuration import InTransitEncryptionConfiguration, InTransitEncryptionConfigurationDict


class EncryptionConfiguration(SdkBaseModel):
    in_transit_encryption_configuration: Optional[InTransitEncryptionConfiguration] = Field(
        default=UNSET, alias="inTransitEncryptionConfiguration"
    )


class EncryptionConfigurationDict(TypedDict):
    in_transit_encryption_configuration: NotRequired[InTransitEncryptionConfigurationDict]
