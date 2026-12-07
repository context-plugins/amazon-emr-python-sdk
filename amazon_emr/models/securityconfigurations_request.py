from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .container_provider import ContainerProvider, ContainerProviderDict
from .security_configuration_data import SecurityConfigurationData, SecurityConfigurationDataDict


class SecurityconfigurationsRequest(SdkBaseModel):
    client_token: str = Field(alias="clientToken")
    """The client idempotency token to use when creating the security configuration."""

    name: str
    """The name of the security configuration."""

    container_provider: Optional[ContainerProvider] = Field(default=UNSET, alias="containerProvider")
    security_configuration_data: SecurityConfigurationData = Field(alias="securityConfigurationData")
    tags: Optional[dict[str, str]] = UNSET
    """The tags to add to the security configuration."""


class SecurityconfigurationsRequestDict(TypedDict):
    client_token: str
    name: str
    container_provider: NotRequired[ContainerProviderDict]
    security_configuration_data: SecurityConfigurationDataDict
    tags: NotRequired[dict[str, str]]
