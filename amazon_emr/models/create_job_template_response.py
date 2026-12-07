from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class CreateJobTemplateResponse(SdkBaseModel):
    id: Optional[str] = UNSET
    """This output display the created job template ID."""

    name: Optional[str] = UNSET
    """This output displays the name of the created job template."""

    arn: Optional[str] = UNSET
    """This output display the ARN of the created job template."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """This output displays the date and time when the job template was created."""


class CreateJobTemplateResponseDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
    arn: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
