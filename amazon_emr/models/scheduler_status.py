from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SchedulerStatus(SdkBaseModel):
    current_in_queue_job_runs: Optional[int] = Field(default=UNSET, alias="currentInQueueJobRuns")
    """The number of job runs currently waiting in the queue (PENDING or SUBMITTED) for the virtual cluster."""

    current_concurrent_job_runs: Optional[int] = Field(default=UNSET, alias="currentConcurrentJobRuns")
    """The number of job runs currently in the RUNNING state for the virtual cluster."""


class SchedulerStatusDict(TypedDict):
    current_in_queue_job_runs: NotRequired[int]
    current_concurrent_job_runs: NotRequired[int]
