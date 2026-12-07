from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetDashboardForJobRunResponse(SdkBaseModel):
    url: Optional[str] = UNSET
    """The URL to view job run's dashboard."""


class GetDashboardForJobRunResponseDict(TypedDict):
    url: NotRequired[str]
