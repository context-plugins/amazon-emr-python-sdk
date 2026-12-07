from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetResourceDashboardResponse(SdkBaseModel):
    url: Optional[str] = UNSET
    """A URL to the resource dashboard. For an active resource, this URL opens the live application UI. For a terminated
    resource, this URL opens the persistent application UI. This value is not included in the response if the URL is not
    available."""


class GetResourceDashboardResponseDict(TypedDict):
    url: NotRequired[str]
