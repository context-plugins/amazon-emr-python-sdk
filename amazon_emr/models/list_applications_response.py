from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .application_summary import ApplicationSummary, ApplicationSummaryDict


class ListApplicationsResponse(SdkBaseModel):
    applications: list[ApplicationSummary]
    """The output lists the specified applications."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The output displays the token for the next set of application results. This is required for pagination and is
    available as a response of the previous request."""


class ListApplicationsResponseDict(TypedDict):
    applications: list[ApplicationSummaryDict]
    next_token: NotRequired[str]
