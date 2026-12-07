from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .scheduler_configuration import SchedulerConfiguration, SchedulerConfigurationDict


class VirtualclustersRequestUpdateVirtualCluster(SdkBaseModel):
    scheduler_configuration: Optional[SchedulerConfiguration] = Field(default=UNSET, alias="schedulerConfiguration")
    client_token: str = Field(alias="clientToken")
    """A unique, case-sensitive identifier that you provide to ensure that the operation completes no more than one
    time. If this token matches a previous request, the service ignores the request, but does not return an error."""


class VirtualclustersRequestUpdateVirtualClusterDict(TypedDict):
    scheduler_configuration: NotRequired[SchedulerConfigurationDict]
    client_token: str
