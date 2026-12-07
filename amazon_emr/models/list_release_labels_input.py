from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .release_label_filter import ReleaseLabelFilter, ReleaseLabelFilterDict


class ListReleaseLabelsInput(SdkBaseModel):
    filters: Optional[ReleaseLabelFilter] = Field(default=UNSET, alias="Filters")
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """Specifies the next page of results. If NextToken is not specified, which is usually the case for the first
    request of ListReleaseLabels, the first page of results are determined by other filtering parameters or by the
    latest version. The ListReleaseLabels request fails if the identity (Amazon Web Services account ID) and all
    filtering parameters are different from the original request, or if the NextToken is expired or tampered with."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """Defines the maximum number of release labels to return in a single response. The default is 100."""


class ListReleaseLabelsInputDict(TypedDict):
    filters: NotRequired[ReleaseLabelFilterDict]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
