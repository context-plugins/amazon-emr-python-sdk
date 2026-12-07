from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeReleaseLabelInput(SdkBaseModel):
    release_label: Optional[str] = Field(default=UNSET, alias="ReleaseLabel")
    """The target release label to be described."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination token. Reserved for future use. Currently set to null."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """Reserved for future use. Currently set to null."""


class DescribeReleaseLabelInputDict(TypedDict):
    release_label: NotRequired[str]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
