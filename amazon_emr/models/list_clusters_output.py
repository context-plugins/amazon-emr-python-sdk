from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cluster_summary import ClusterSummary, ClusterSummaryDict


class ListClustersOutput(SdkBaseModel):
    clusters: Optional[list[ClusterSummary]] = Field(default=UNSET, alias="Clusters")
    """The list of clusters for the account based on the given filters."""

    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """The pagination token that indicates the next set of results to retrieve."""


class ListClustersOutputDict(TypedDict):
    clusters: NotRequired[list[ClusterSummaryDict]]
    marker: NotRequired[str]
