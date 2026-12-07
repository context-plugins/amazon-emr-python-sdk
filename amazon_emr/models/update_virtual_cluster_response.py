from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .virtual_cluster import VirtualCluster, VirtualClusterDict


class UpdateVirtualClusterResponse(SdkBaseModel):
    virtual_cluster: Optional[VirtualCluster] = Field(default=UNSET, alias="virtualCluster")


class UpdateVirtualClusterResponseDict(TypedDict):
    virtual_cluster: NotRequired[VirtualClusterDict]
