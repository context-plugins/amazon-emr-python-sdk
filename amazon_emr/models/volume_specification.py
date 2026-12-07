from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class VolumeSpecification(SdkBaseModel):
    volume_type: str = Field(alias="VolumeType")
    """The volume type. Volume types supported are gp3, gp2, io1, st1, sc1, and standard."""

    iops: Optional[int] = Field(default=UNSET, alias="Iops")
    """The number of I/O operations per second (IOPS) that the volume supports."""

    size_in_gb: int = Field(alias="SizeInGB")
    """The volume size, in gibibytes (GiB). This can be a number from 1 - 1024. If the volume type is EBS-optimized, the
    minimum value is 10."""

    throughput: Optional[int] = Field(default=UNSET, alias="Throughput")
    """The throughput, in mebibyte per second (MiB/s). This optional parameter can be a number from 125 - 1000 and is
    valid only for gp3 volumes."""


class VolumeSpecificationDict(TypedDict):
    volume_type: str
    iops: NotRequired[int]
    size_in_gb: int
    throughput: NotRequired[int]
