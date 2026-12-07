from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteVirtualClusterResponse(SdkBaseModel):
    id: Optional[str] = UNSET
    """This output contains the ID of the virtual cluster that will be deleted."""


class DeleteVirtualClusterResponseDict(TypedDict):
    id: NotRequired[str]
