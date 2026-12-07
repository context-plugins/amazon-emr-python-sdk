from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .instance_group_modify_config import InstanceGroupModifyConfig, InstanceGroupModifyConfigDict


class ModifyInstanceGroupsInput(SdkBaseModel):
    cluster_id: Optional[str] = Field(default=UNSET, alias="ClusterId")
    """The ID of the cluster to which the instance group belongs."""

    instance_groups: Optional[list[InstanceGroupModifyConfig]] = Field(default=UNSET, alias="InstanceGroups")
    """Instance groups to change."""


class ModifyInstanceGroupsInputDict(TypedDict):
    cluster_id: NotRequired[str]
    instance_groups: NotRequired[list[InstanceGroupModifyConfigDict]]
