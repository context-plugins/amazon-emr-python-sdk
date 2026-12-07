from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateApplicationResponse(SdkBaseModel):
    application_id: str = Field(alias="applicationId")
    """The output contains the application ID."""

    name: Optional[str] = UNSET
    """The output contains the name of the application."""

    arn: str
    """The output contains the ARN of the application."""


class CreateApplicationResponseDict(TypedDict):
    application_id: str
    name: NotRequired[str]
    arn: str
