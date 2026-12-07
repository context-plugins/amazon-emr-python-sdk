from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .configuration import Configuration, ConfigurationDict
from .enums.reconfiguration_type import ReconfigurationTypeOrStr
from .shrink_policy import ShrinkPolicy, ShrinkPolicyDict


class InstanceGroupModifyConfig(SdkBaseModel):
    instance_group_id: str = Field(alias="InstanceGroupId")
    """Unique ID of the instance group to modify."""

    instance_count: Optional[int] = Field(default=UNSET, alias="InstanceCount")
    """Target size for the instance group."""

    ec2_instance_ids_to_terminate: Optional[list[str]] = Field(default=UNSET, alias="EC2InstanceIdsToTerminate")
    """The Amazon EC2 InstanceIds to terminate. After you terminate the instances, the instance group will not return to
    its original requested size."""

    shrink_policy: Optional[ShrinkPolicy] = Field(default=UNSET, alias="ShrinkPolicy")
    reconfiguration_type: Optional[ReconfigurationTypeOrStr] = Field(default=UNSET, alias="ReconfigurationType")
    """Type of reconfiguration requested. Valid values are MERGE and OVERWRITE."""

    configurations: Optional[list[Configuration]] = Field(default=UNSET, alias="Configurations")
    """A list of new or modified configurations to apply for an instance group."""


class InstanceGroupModifyConfigDict(TypedDict):
    instance_group_id: str
    instance_count: NotRequired[int]
    ec2_instance_ids_to_terminate: NotRequired[list[str]]
    shrink_policy: NotRequired[ShrinkPolicyDict]
    reconfiguration_type: NotRequired[ReconfigurationTypeOrStr]
    configurations: NotRequired[list[ConfigurationDict]]
