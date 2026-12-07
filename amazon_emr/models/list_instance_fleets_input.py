from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListInstanceFleetsInput(SdkBaseModel):
    cluster_id: str = Field(alias="ClusterId")
    """The unique identifier of the cluster."""

    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """The pagination token that indicates the next set of results to retrieve."""


class ListInstanceFleetsInputDict(TypedDict):
    cluster_id: str
    marker: NotRequired[str]
