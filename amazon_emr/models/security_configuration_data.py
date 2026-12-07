from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .authentication_configuration import AuthenticationConfiguration, AuthenticationConfigurationDict
from .authorization_configuration import AuthorizationConfiguration, AuthorizationConfigurationDict


class SecurityConfigurationData(SdkBaseModel):
    authorization_configuration: Optional[AuthorizationConfiguration] = Field(
        default=UNSET, alias="authorizationConfiguration"
    )
    authentication_configuration: Optional[AuthenticationConfiguration] = Field(
        default=UNSET, alias="authenticationConfiguration"
    )


class SecurityConfigurationDataDict(TypedDict):
    authorization_configuration: NotRequired[AuthorizationConfigurationDict]
    authentication_configuration: NotRequired[AuthenticationConfigurationDict]
