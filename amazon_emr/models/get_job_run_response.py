from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .emr_serverless_job_run import EmrServerlessJobRun, EmrServerlessJobRunDict


class GetJobRunResponse(SdkBaseModel):
    job_run: EmrServerlessJobRun = Field(alias="jobRun")


class GetJobRunResponseDict(TypedDict):
    job_run: EmrServerlessJobRunDict
