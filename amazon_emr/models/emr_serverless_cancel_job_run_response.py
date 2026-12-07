from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class EmrServerlessCancelJobRunResponse(SdkBaseModel):
    application_id: str = Field(alias="applicationId")
    """The output contains the application ID on which the job run is cancelled."""

    job_run_id: str = Field(alias="jobRunId")
    """The output contains the ID of the cancelled job run."""


class EmrServerlessCancelJobRunResponseDict(TypedDict):
    application_id: str
    job_run_id: str
