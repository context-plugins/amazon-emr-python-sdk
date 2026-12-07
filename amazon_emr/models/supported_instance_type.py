from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SupportedInstanceType(SdkBaseModel):
    type_: Optional[str] = Field(default=UNSET, alias="Type")
    """The Amazon EC2 instance type, for example m5.xlarge, of the SupportedInstanceType."""

    memory_gb: Optional[float] = Field(default=UNSET, alias="MemoryGB")
    """The amount of memory that is available to Amazon EMR from the SupportedInstanceType. The kernel and hypervisor
    software consume some memory, so this value might be lower than the overall memory for the instance type."""

    storage_gb: Optional[int] = Field(default=UNSET, alias="StorageGB")
    """StorageGB represents the storage capacity of the SupportedInstanceType. This value is 0 for Amazon EBS-only
    instance types."""

    vcpu: Optional[int] = Field(default=UNSET, alias="VCPU")
    """The number of vCPUs available for the SupportedInstanceType."""

    is64_bits_only: Optional[bool] = Field(default=UNSET, alias="Is64BitsOnly")
    """Indicates whether the SupportedInstanceType only supports 64-bit architecture."""

    instance_family_id: Optional[str] = Field(default=UNSET, alias="InstanceFamilyId")
    """The Amazon EC2 family and generation for the SupportedInstanceType."""

    ebs_optimized_available: Optional[bool] = Field(default=UNSET, alias="EbsOptimizedAvailable")
    """Indicates whether the SupportedInstanceType supports Amazon EBS optimization."""

    ebs_optimized_by_default: Optional[bool] = Field(default=UNSET, alias="EbsOptimizedByDefault")
    """Indicates whether the SupportedInstanceType uses Amazon EBS optimization by default."""

    number_of_disks: Optional[int] = Field(default=UNSET, alias="NumberOfDisks")
    """Number of disks for the SupportedInstanceType. This value is 0 for Amazon EBS-only instance types."""

    ebs_storage_only: Optional[bool] = Field(default=UNSET, alias="EbsStorageOnly")
    """Indicates whether the SupportedInstanceType only supports Amazon EBS."""

    architecture: Optional[str] = Field(default=UNSET, alias="Architecture")
    """The CPU architecture, for example X86_64 or AARCH64."""


class SupportedInstanceTypeDict(TypedDict):
    type_: NotRequired[str]
    memory_gb: NotRequired[float]
    storage_gb: NotRequired[int]
    vcpu: NotRequired[int]
    is64_bits_only: NotRequired[bool]
    instance_family_id: NotRequired[str]
    ebs_optimized_available: NotRequired[bool]
    ebs_optimized_by_default: NotRequired[bool]
    number_of_disks: NotRequired[int]
    ebs_storage_only: NotRequired[bool]
    architecture: NotRequired[str]
