from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateVirtualClusterResponse(SdkBaseModel):
    id: Optional[str] = UNSET
    """This output contains the virtual cluster ID."""

    name: Optional[str] = UNSET
    """This output contains the name of the virtual cluster."""

    arn: Optional[str] = UNSET
    """This output contains the ARN of virtual cluster."""


class CreateVirtualClusterResponseDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
    arn: NotRequired[str]
