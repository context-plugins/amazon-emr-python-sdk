from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .job_run_attempt_summary import JobRunAttemptSummary, JobRunAttemptSummaryDict


class ListJobRunAttemptsResponse(SdkBaseModel):
    job_run_attempts: list[JobRunAttemptSummary] = Field(alias="jobRunAttempts")
    """The array of the listed job run attempt objects."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The output displays the token for the next set of application results. This is required for pagination and is
    available as a response of the previous request."""


class ListJobRunAttemptsResponseDict(TypedDict):
    job_run_attempts: list[JobRunAttemptSummaryDict]
    next_token: NotRequired[str]
