from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListInstanceGroupsInput(SdkBaseModel):
    cluster_id: str = Field(alias="ClusterId")
    """The identifier of the cluster for which to list the instance groups."""

    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """The pagination token that indicates the next set of results to retrieve."""


class ListInstanceGroupsInputDict(TypedDict):
    cluster_id: str
    marker: NotRequired[str]
