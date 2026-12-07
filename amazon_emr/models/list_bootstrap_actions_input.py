from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListBootstrapActionsInput(SdkBaseModel):
    cluster_id: str = Field(alias="ClusterId")
    """The cluster identifier for the bootstrap actions to list."""

    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """The pagination token that indicates the next set of results to retrieve."""


class ListBootstrapActionsInputDict(TypedDict):
    cluster_id: str
    marker: NotRequired[str]
