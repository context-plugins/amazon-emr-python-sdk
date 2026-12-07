from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .instance_group_config import InstanceGroupConfig, InstanceGroupConfigDict


class AddInstanceGroupsInput(SdkBaseModel):
    instance_groups: list[InstanceGroupConfig] = Field(alias="InstanceGroups")
    """Instance groups to add."""

    job_flow_id: str = Field(alias="JobFlowId")
    """Job flow in which to add the instance groups."""


class AddInstanceGroupsInputDict(TypedDict):
    instance_groups: list[InstanceGroupConfigDict]
    job_flow_id: str
