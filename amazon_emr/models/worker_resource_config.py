from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class WorkerResourceConfig(SdkBaseModel):
    cpu: str
    """The CPU requirements for every worker instance of the worker type."""

    memory: str
    """The memory requirements for every worker instance of the worker type."""

    disk: Optional[str] = UNSET
    """The disk requirements for every worker instance of the worker type."""

    disk_type: Optional[str] = Field(default=UNSET, alias="diskType")
    """The disk type for every worker instance of the work type. Shuffle optimized disks have higher performance
    characteristics and are better for shuffle heavy workloads. Default is STANDARD."""


class WorkerResourceConfigDict(TypedDict):
    cpu: str
    memory: str
    disk: NotRequired[str]
    disk_type: NotRequired[str]
