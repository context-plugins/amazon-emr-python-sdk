from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.instance_role_amazon_emr_operations_api import InstanceRoleAmazonEmrOperationsApiOrStr
from .enums.market_variant_olrmza import MarketVariantOlrmzaOrStr
from .enums.state_instance_group_detail import StateInstanceGroupDetailOrStr


class InstanceGroupDetail(SdkBaseModel):
    instance_group_id: Optional[str] = Field(default=UNSET, alias="InstanceGroupId")
    """Unique identifier for the instance group."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """Friendly name for the instance group."""

    market: MarketVariantOlrmzaOrStr = Field(alias="Market")
    """Market type of the Amazon EC2 instances used to create a cluster node."""

    instance_role: InstanceRoleAmazonEmrOperationsApiOrStr = Field(alias="InstanceRole")
    """Instance group role in the cluster"""

    bid_price: Optional[str] = Field(default=UNSET, alias="BidPrice")
    """The bid price for each Amazon EC2 Spot Instance type as defined by InstanceType. Expressed in USD. If neither
    BidPrice nor BidPriceAsPercentageOfOnDemandPrice is provided, BidPriceAsPercentageOfOnDemandPrice defaults to
    100%."""

    instance_type: str = Field(alias="InstanceType")
    """Amazon EC2 instance type."""

    instance_request_count: int = Field(alias="InstanceRequestCount")
    """Target number of instances to run in the instance group."""

    instance_running_count: int = Field(alias="InstanceRunningCount")
    """Actual count of running instances."""

    state: StateInstanceGroupDetailOrStr = Field(alias="State")
    """State of instance group. The following values are no longer supported: STARTING, TERMINATED, and FAILED."""

    last_state_change_reason: Optional[str] = Field(default=UNSET, alias="LastStateChangeReason")
    """Details regarding the state of the instance group."""

    creation_date_time: RFC3339DateTime = Field(alias="CreationDateTime")
    """The date/time the instance group was created."""

    start_date_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartDateTime")
    """The date/time the instance group was started."""

    ready_date_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ReadyDateTime")
    """The date/time the instance group was available to the cluster."""

    end_date_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EndDateTime")
    """The date/time the instance group was terminated."""

    custom_ami_id: Optional[str] = Field(default=UNSET, alias="CustomAmiId")
    """The custom AMI ID to use for the provisioned instance group."""


class InstanceGroupDetailDict(TypedDict):
    instance_group_id: NotRequired[str]
    name: NotRequired[str]
    market: MarketVariantOlrmzaOrStr
    instance_role: InstanceRoleAmazonEmrOperationsApiOrStr
    bid_price: NotRequired[str]
    instance_type: str
    instance_request_count: int
    instance_running_count: int
    state: StateInstanceGroupDetailOrStr
    last_state_change_reason: NotRequired[str]
    creation_date_time: RFC3339DateTime
    start_date_time: NotRequired[RFC3339DateTime]
    ready_date_time: NotRequired[RFC3339DateTime]
    end_date_time: NotRequired[RFC3339DateTime]
    custom_ami_id: NotRequired[str]
