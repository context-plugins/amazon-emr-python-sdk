from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ebs_block_device_config import EbsBlockDeviceConfig, EbsBlockDeviceConfigDict


class EbsConfiguration(SdkBaseModel):
    ebs_block_device_configs: Optional[list[EbsBlockDeviceConfig]] = Field(default=UNSET, alias="EbsBlockDeviceConfigs")
    """An array of Amazon EBS volume specifications attached to a cluster instance."""

    ebs_optimized: Optional[bool] = Field(default=UNSET, alias="EbsOptimized")
    """Indicates whether an Amazon EBS volume is EBS-optimized. The default is false. You should explicitly set this
    value to true to enable the Amazon EBS-optimized setting for an EC2 instance."""


class EbsConfigurationDict(TypedDict):
    ebs_block_device_configs: NotRequired[list[EbsBlockDeviceConfigDict]]
    ebs_optimized: NotRequired[bool]
