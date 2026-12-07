from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListReleaseLabelsOutput(SdkBaseModel):
    release_labels: Optional[list[str]] = Field(default=UNSET, alias="ReleaseLabels")
    """The returned release labels."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """Used to paginate the next page of results if specified in the next ListReleaseLabels request."""


class ListReleaseLabelsOutputDict(TypedDict):
    release_labels: NotRequired[list[str]]
    next_token: NotRequired[str]
