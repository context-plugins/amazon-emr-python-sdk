from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .job_template import JobTemplate, JobTemplateDict


class DescribeJobTemplateResponse(SdkBaseModel):
    job_template: Optional[JobTemplate] = Field(default=UNSET, alias="jobTemplate")


class DescribeJobTemplateResponseDict(TypedDict):
    job_template: NotRequired[JobTemplateDict]
