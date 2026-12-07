from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ResourceUtilization(SdkBaseModel):
    v_cpu_hour: Optional[float] = Field(default=UNSET, alias="vCPUHour")
    """The aggregated vCPU used per hour from the time the job starts executing until the job is terminated."""

    memory_gb_hour: Optional[float] = Field(default=UNSET, alias="memoryGBHour")
    """The aggregated memory used per hour from the time the job starts executing until the job is terminated."""

    storage_gb_hour: Optional[float] = Field(default=UNSET, alias="storageGBHour")
    """The aggregated storage used per hour from the time the job starts executing until the job is terminated."""


class ResourceUtilizationDict(TypedDict):
    v_cpu_hour: NotRequired[float]
    memory_gb_hour: NotRequired[float]
    storage_gb_hour: NotRequired[float]
