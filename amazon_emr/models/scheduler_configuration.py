from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SchedulerConfiguration(SdkBaseModel):
    max_in_queue_job_runs: Optional[int] = Field(default=UNSET, alias="maxInQueueJobRuns")
    """The maximum number of job runs that can be in the PENDING or SUBMITTED state at any time for the virtual cluster.
    When the queue is full, the service rejects StartJobRun requests with a ValidationException. If you omit this field,
    the service applies no queue-depth limit."""

    max_concurrent_job_runs: Optional[int] = Field(default=UNSET, alias="maxConcurrentJobRuns")
    """The maximum number of job runs that can be in the RUNNING state at any time for the virtual cluster. As running
    slots free up, queued job runs start automatically. If you omit this field, the service applies no concurrency
    limit."""


class SchedulerConfigurationDict(TypedDict):
    max_in_queue_job_runs: NotRequired[int]
    max_concurrent_job_runs: NotRequired[int]
