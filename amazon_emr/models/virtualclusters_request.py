from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .container_provider import ContainerProvider, ContainerProviderDict
from .scheduler_configuration import SchedulerConfiguration, SchedulerConfigurationDict


class VirtualclustersRequest(SdkBaseModel):
    name: str
    """The specified name of the virtual cluster."""

    container_provider: ContainerProvider = Field(alias="containerProvider")
    client_token: str = Field(alias="clientToken")
    """The client token of the virtual cluster."""

    tags: Optional[dict[str, str]] = UNSET
    """The tags assigned to the virtual cluster."""

    security_configuration_id: Optional[str] = Field(default=UNSET, alias="securityConfigurationId")
    """The ID of the security configuration."""

    session_enabled: Optional[bool] = Field(default=UNSET, alias="sessionEnabled")
    """Indicates whether the virtual cluster has session support enabled."""

    scheduler_configuration: Optional[SchedulerConfiguration] = Field(default=UNSET, alias="schedulerConfiguration")


class VirtualclustersRequestDict(TypedDict):
    name: str
    container_provider: ContainerProviderDict
    client_token: str
    tags: NotRequired[dict[str, str]]
    security_configuration_id: NotRequired[str]
    session_enabled: NotRequired[bool]
    scheduler_configuration: NotRequired[SchedulerConfigurationDict]
