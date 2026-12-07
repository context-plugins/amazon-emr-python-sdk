from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .encryption_configuration import EncryptionConfiguration, EncryptionConfigurationDict
from .lake_formation_configuration import LakeFormationConfiguration, LakeFormationConfigurationDict


class AuthorizationConfiguration(SdkBaseModel):
    lake_formation_configuration: Optional[LakeFormationConfiguration] = Field(
        default=UNSET, alias="lakeFormationConfiguration"
    )
    encryption_configuration: Optional[EncryptionConfiguration] = Field(default=UNSET, alias="encryptionConfiguration")


class AuthorizationConfigurationDict(TypedDict):
    lake_formation_configuration: NotRequired[LakeFormationConfigurationDict]
    encryption_configuration: NotRequired[EncryptionConfigurationDict]
