from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .job_template import JobTemplate, JobTemplateDict


class ListJobTemplatesResponse(SdkBaseModel):
    templates: Optional[list[JobTemplate]] = UNSET
    """This output lists information about the specified job templates."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """This output displays the token for the next set of job templates."""


class ListJobTemplatesResponseDict(TypedDict):
    templates: NotRequired[list[JobTemplateDict]]
    next_token: NotRequired[str]
