from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EbsVolume(SdkBaseModel):
    device: Optional[str] = Field(default=UNSET, alias="Device")
    """The device name that is exposed to the instance, such as /dev/sdh."""

    volume_id: Optional[str] = Field(default=UNSET, alias="VolumeId")
    """The volume identifier of the EBS volume."""


class EbsVolumeDict(TypedDict):
    device: NotRequired[str]
    volume_id: NotRequired[str]
