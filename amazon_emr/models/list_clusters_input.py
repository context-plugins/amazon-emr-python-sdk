from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.cluster_state import ClusterStateOrStr


class ListClustersInput(SdkBaseModel):
    created_after: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedAfter")
    """The creation date and time beginning value filter for listing clusters."""

    created_before: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedBefore")
    """The creation date and time end value filter for listing clusters."""

    cluster_states: Optional[list[ClusterStateOrStr]] = Field(default=UNSET, alias="ClusterStates")
    """The cluster state filters to apply when listing clusters. Clusters that change state while this action runs may
    be not be returned as expected in the list of clusters."""

    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """The pagination token that indicates the next set of results to retrieve."""


class ListClustersInputDict(TypedDict):
    created_after: NotRequired[RFC3339DateTime]
    created_before: NotRequired[RFC3339DateTime]
    cluster_states: NotRequired[list[ClusterStateOrStr]]
    marker: NotRequired[str]
