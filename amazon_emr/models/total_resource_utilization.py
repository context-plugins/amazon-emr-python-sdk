from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TotalResourceUtilization(SdkBaseModel):
    v_cpu_hour: Optional[float] = Field(default=UNSET, alias="vCPUHour")
    """The aggregated vCPU used per hour from the time job start executing till the time job is terminated."""

    memory_gb_hour: Optional[float] = Field(default=UNSET, alias="memoryGBHour")
    """The aggregated memory used per hour from the time job start executing till the time job is terminated."""

    storage_gb_hour: Optional[float] = Field(default=UNSET, alias="storageGBHour")
    """The aggregated storage used per hour from the time job start executing till the time job is terminated."""


class TotalResourceUtilizationDict(TypedDict):
    v_cpu_hour: NotRequired[float]
    memory_gb_hour: NotRequired[float]
    storage_gb_hour: NotRequired[float]
