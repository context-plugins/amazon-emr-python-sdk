from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .job_run import JobRun, JobRunDict


class DescribeJobRunResponse(SdkBaseModel):
    job_run: Optional[JobRun] = Field(default=UNSET, alias="jobRun")


class DescribeJobRunResponseDict(TypedDict):
    job_run: NotRequired[JobRunDict]
