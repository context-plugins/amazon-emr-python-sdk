from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EmrServerlessSchedulerConfiguration(SdkBaseModel):
    queue_timeout_minutes: Optional[int] = Field(default=UNSET, alias="queueTimeoutMinutes")
    """The maximum duration in minutes for the job in QUEUED state. If scheduler configuration is enabled on your
    application, the default value is 360 minutes (6 hours). The valid range is from 15 to 720."""

    max_concurrent_runs: Optional[int] = Field(default=UNSET, alias="maxConcurrentRuns")
    """The maximum concurrent job runs on this application. If scheduler configuration is enabled on your application,
    the default value is 15. The valid range is 1 to 1000."""


class EmrServerlessSchedulerConfigurationDict(TypedDict):
    queue_timeout_minutes: NotRequired[int]
    max_concurrent_runs: NotRequired[int]
