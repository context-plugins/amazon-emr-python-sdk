from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListSupportedInstanceTypesInput(SdkBaseModel):
    release_label: str = Field(alias="ReleaseLabel")
    """The Amazon EMR release label determines the versions of open-source application packages that Amazon EMR has
    installed on the cluster. Release labels are in the format emr-x.x.x, where x.x.x is an Amazon EMR release number
    such as emr-6.10.0. For more information about Amazon EMR releases and their included application versions and
    features, see the Amazon EMR Release Guide ."""

    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """The pagination token that marks the next set of results to retrieve."""


class ListSupportedInstanceTypesInputDict(TypedDict):
    release_label: str
    marker: NotRequired[str]
