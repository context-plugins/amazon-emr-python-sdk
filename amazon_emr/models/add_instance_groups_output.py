from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AddInstanceGroupsOutput(SdkBaseModel):
    job_flow_id: Optional[str] = Field(default=UNSET, alias="JobFlowId")
    """The job flow ID in which the instance groups are added."""

    instance_group_ids: Optional[list[str]] = Field(default=UNSET, alias="InstanceGroupIds")
    """Instance group IDs of the newly created instance groups."""

    cluster_arn: Optional[str] = Field(default=UNSET, alias="ClusterArn")
    """The Amazon Resource Name of the cluster."""


class AddInstanceGroupsOutputDict(TypedDict):
    job_flow_id: NotRequired[str]
    instance_group_ids: NotRequired[list[str]]
    cluster_arn: NotRequired[str]
