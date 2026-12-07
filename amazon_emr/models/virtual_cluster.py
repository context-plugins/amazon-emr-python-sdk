from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .container_provider import ContainerProvider, ContainerProviderDict
from .enums.state_amazon_emr_virtual_clusters_api import StateAmazonEmrVirtualClustersApiOrStr
from .scheduler_configuration import SchedulerConfiguration, SchedulerConfigurationDict
from .scheduler_status import SchedulerStatus, SchedulerStatusDict


class VirtualCluster(SdkBaseModel):
    id: Optional[str] = UNSET
    """The ID of the virtual cluster."""

    name: Optional[str] = UNSET
    """The name of the virtual cluster."""

    arn: Optional[str] = UNSET
    """The ARN of the virtual cluster."""

    state: Optional[StateAmazonEmrVirtualClustersApiOrStr] = UNSET
    """The state of the virtual cluster."""

    container_provider: Optional[ContainerProvider] = Field(default=UNSET, alias="containerProvider")
    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The date and time when the virtual cluster is created."""

    tags: Optional[dict[str, str]] = UNSET
    """The assigned tags of the virtual cluster."""

    security_configuration_id: Optional[str] = Field(default=UNSET, alias="securityConfigurationId")
    """The ID of the security configuration."""

    session_enabled: Optional[bool] = Field(default=UNSET, alias="sessionEnabled")
    """Specifies whether the virtual cluster has session support enabled."""

    scheduler_configuration: Optional[SchedulerConfiguration] = Field(default=UNSET, alias="schedulerConfiguration")
    scheduler_status: Optional[SchedulerStatus] = Field(default=UNSET, alias="schedulerStatus")


class VirtualClusterDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
    arn: NotRequired[str]
    state: NotRequired[StateAmazonEmrVirtualClustersApiOrStr]
    container_provider: NotRequired[ContainerProviderDict]
    created_at: NotRequired[RFC3339DateTime]
    tags: NotRequired[dict[str, str]]
    security_configuration_id: NotRequired[str]
    session_enabled: NotRequired[bool]
    scheduler_configuration: NotRequired[SchedulerConfigurationDict]
    scheduler_status: NotRequired[SchedulerStatusDict]
