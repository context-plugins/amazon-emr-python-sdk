from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .on_demand_provisioning_specification import (
    OnDemandProvisioningSpecification,
    OnDemandProvisioningSpecificationDict,
)
from .spot_provisioning_specification import SpotProvisioningSpecification, SpotProvisioningSpecificationDict


class InstanceFleetProvisioningSpecifications(SdkBaseModel):
    spot_specification: Optional[SpotProvisioningSpecification] = Field(default=UNSET, alias="SpotSpecification")
    on_demand_specification: Optional[OnDemandProvisioningSpecification] = Field(
        default=UNSET, alias="OnDemandSpecification"
    )


class InstanceFleetProvisioningSpecificationsDict(TypedDict):
    spot_specification: NotRequired[SpotProvisioningSpecificationDict]
    on_demand_specification: NotRequired[OnDemandProvisioningSpecificationDict]
