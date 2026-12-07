from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .supported_instance_type import SupportedInstanceType, SupportedInstanceTypeDict


class ListSupportedInstanceTypesOutput(SdkBaseModel):
    supported_instance_types: Optional[list[SupportedInstanceType]] = Field(
        default=UNSET, alias="SupportedInstanceTypes"
    )
    """The list of instance types that the release specified in ListSupportedInstanceTypesInput$ReleaseLabel supports,
    filtered by Amazon Web Services Region."""

    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """The pagination token that marks the next set of results to retrieve."""


class ListSupportedInstanceTypesOutputDict(TypedDict):
    supported_instance_types: NotRequired[list[SupportedInstanceTypeDict]]
    marker: NotRequired[str]
