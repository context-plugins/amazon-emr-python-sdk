from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .job_run import JobRun, JobRunDict


class ListJobRunsResponse(SdkBaseModel):
    job_runs: Optional[list[JobRun]] = Field(default=UNSET, alias="jobRuns")
    """This output lists information about the specified job runs."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """This output displays the token for the next set of job runs."""


class ListJobRunsResponseDict(TypedDict):
    job_runs: NotRequired[list[JobRunDict]]
    next_token: NotRequired[str]
