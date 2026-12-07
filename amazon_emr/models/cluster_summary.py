from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cluster_status import ClusterStatus, ClusterStatusDict


class ClusterSummary(SdkBaseModel):
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The unique identifier for the cluster."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the cluster."""

    status: Optional[ClusterStatus] = Field(default=UNSET, alias="Status")
    normalized_instance_hours: Optional[int] = Field(default=UNSET, alias="NormalizedInstanceHours")
    """An approximation of the cost of the cluster, represented in m1.small/hours. This value is incremented one time
    for every hour an m1.small instance runs. Larger instances are weighted more, so an Amazon EC2 instance that is
    roughly four times more expensive would result in the normalized instance hours being incremented by four. This
    result is only an approximation and does not reflect the actual billing rate."""

    cluster_arn: Optional[str] = Field(default=UNSET, alias="ClusterArn")
    """The Amazon Resource Name of the cluster."""

    outpost_arn: Optional[str] = Field(default=UNSET, alias="OutpostArn")
    """The Amazon Resource Name (ARN) of the Outpost where the cluster is launched."""


class ClusterSummaryDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
    status: NotRequired[ClusterStatusDict]
    normalized_instance_hours: NotRequired[int]
    cluster_arn: NotRequired[str]
    outpost_arn: NotRequired[str]
