from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .volume_specification import VolumeSpecification, VolumeSpecificationDict


class EbsBlockDevice(SdkBaseModel):
    volume_specification: Optional[VolumeSpecification] = Field(default=UNSET, alias="VolumeSpecification")
    device: Optional[str] = Field(default=UNSET, alias="Device")
    """The device name that is exposed to the instance, such as /dev/sdh."""


class EbsBlockDeviceDict(TypedDict):
    volume_specification: NotRequired[VolumeSpecificationDict]
    device: NotRequired[str]
