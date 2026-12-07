from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .volume_specification import VolumeSpecification, VolumeSpecificationDict


class EbsBlockDeviceConfig(SdkBaseModel):
    volume_specification: VolumeSpecification = Field(alias="VolumeSpecification")
    volumes_per_instance: Optional[int] = Field(default=UNSET, alias="VolumesPerInstance")
    """Number of EBS volumes with a specific volume configuration that are associated with every instance in the
    instance group"""


class EbsBlockDeviceConfigDict(TypedDict):
    volume_specification: VolumeSpecificationDict
    volumes_per_instance: NotRequired[int]
