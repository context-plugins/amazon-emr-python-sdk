from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .virtual_cluster import VirtualCluster, VirtualClusterDict


class ListVirtualClustersResponse(SdkBaseModel):
    virtual_clusters: Optional[list[VirtualCluster]] = Field(default=UNSET, alias="virtualClusters")
    """This output lists the specified virtual clusters."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """This output displays the token for the next set of virtual clusters."""


class ListVirtualClustersResponseDict(TypedDict):
    virtual_clusters: NotRequired[list[VirtualClusterDict]]
    next_token: NotRequired[str]
