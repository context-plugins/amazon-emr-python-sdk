from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class EmrServerlessStartJobRunResponse(SdkBaseModel):
    application_id: str = Field(alias="applicationId")
    """This output displays the application ID on which the job run was submitted."""

    job_run_id: str = Field(alias="jobRunId")
    """The output contains the ID of the started job run."""

    arn: str
    """This output displays the ARN of the job run.."""


class EmrServerlessStartJobRunResponseDict(TypedDict):
    application_id: str
    job_run_id: str
    arn: str
