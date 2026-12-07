from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .job_run_summary import JobRunSummary, JobRunSummaryDict


class EmrServerlessListJobRunsResponse(SdkBaseModel):
    job_runs: list[JobRunSummary] = Field(alias="jobRuns")
    """The output lists information about the specified job runs."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The output displays the token for the next set of job run results. This is required for pagination and is
    available as a response of the previous request."""


class EmrServerlessListJobRunsResponseDict(TypedDict):
    job_runs: list[JobRunSummaryDict]
    next_token: NotRequired[str]
