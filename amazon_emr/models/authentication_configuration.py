from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .iam_configuration import IamConfiguration, IamConfigurationDict
from .identity_center_configuration import IdentityCenterConfiguration, IdentityCenterConfigurationDict


class AuthenticationConfiguration(SdkBaseModel):
    identity_center_configuration: Optional[IdentityCenterConfiguration] = Field(
        default=UNSET, alias="identityCenterConfiguration"
    )
    iam_configuration: Optional[IamConfiguration] = Field(default=UNSET, alias="iamConfiguration")


class AuthenticationConfigurationDict(TypedDict):
    identity_center_configuration: NotRequired[IdentityCenterConfigurationDict]
    iam_configuration: NotRequired[IamConfigurationDict]
