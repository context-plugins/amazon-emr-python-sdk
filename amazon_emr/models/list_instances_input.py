from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.instance_fleet_type_list_instances_input import InstanceFleetTypeListInstancesInputOrStr
from .enums.instance_group_type_amazon_emr_operations_api import InstanceGroupTypeAmazonEmrOperationsApiOrStr
from .enums.instance_state import InstanceStateOrStr


class ListInstancesInput(SdkBaseModel):
    cluster_id: str = Field(alias="ClusterId")
    """The identifier of the cluster for which to list the instances."""

    instance_group_id: Optional[str] = Field(default=UNSET, alias="InstanceGroupId")
    """The identifier of the instance group for which to list the instances."""

    instance_group_types: Optional[list[InstanceGroupTypeAmazonEmrOperationsApiOrStr]] = Field(
        default=UNSET, alias="InstanceGroupTypes"
    )
    """The type of instance group for which to list the instances."""

    instance_fleet_id: Optional[str] = Field(default=UNSET, alias="InstanceFleetId")
    """The unique identifier of the instance fleet."""

    instance_fleet_type: Optional[InstanceFleetTypeListInstancesInputOrStr] = Field(
        default=UNSET, alias="InstanceFleetType"
    )
    """The node type of the instance fleet. For example MASTER, CORE, or TASK."""

    instance_states: Optional[list[InstanceStateOrStr]] = Field(default=UNSET, alias="InstanceStates")
    """A list of instance states that will filter the instances returned with this request."""

    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """The pagination token that indicates the next set of results to retrieve."""


class ListInstancesInputDict(TypedDict):
    cluster_id: str
    instance_group_id: NotRequired[str]
    instance_group_types: NotRequired[list[InstanceGroupTypeAmazonEmrOperationsApiOrStr]]
    instance_fleet_id: NotRequired[str]
    instance_fleet_type: NotRequired[InstanceFleetTypeListInstancesInputOrStr]
    instance_states: NotRequired[list[InstanceStateOrStr]]
    marker: NotRequired[str]
