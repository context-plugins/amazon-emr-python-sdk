from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MaximumAllowedResources(SdkBaseModel):
    cpu: str
    """The maximum allowed CPU for an application."""

    memory: str
    """The maximum allowed resources for an application."""

    disk: Optional[str] = UNSET
    """The maximum allowed disk for an application."""


class MaximumAllowedResourcesDict(TypedDict):
    cpu: str
    memory: str
    disk: NotRequired[str]
