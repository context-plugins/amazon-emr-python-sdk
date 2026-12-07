from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .on_demand_resizing_specification import OnDemandResizingSpecification, OnDemandResizingSpecificationDict
from .spot_resizing_specification import SpotResizingSpecification, SpotResizingSpecificationDict


class InstanceFleetResizingSpecifications(SdkBaseModel):
    spot_resize_specification: Optional[SpotResizingSpecification] = Field(
        default=UNSET, alias="SpotResizeSpecification"
    )
    on_demand_resize_specification: Optional[OnDemandResizingSpecification] = Field(
        default=UNSET, alias="OnDemandResizeSpecification"
    )


class InstanceFleetResizingSpecificationsDict(TypedDict):
    spot_resize_specification: NotRequired[SpotResizingSpecificationDict]
    on_demand_resize_specification: NotRequired[OnDemandResizingSpecificationDict]
