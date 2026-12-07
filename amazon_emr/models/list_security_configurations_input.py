from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListSecurityConfigurationsInput(SdkBaseModel):
    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """The pagination token that indicates the set of results to retrieve."""


class ListSecurityConfigurationsInputDict(TypedDict):
    marker: NotRequired[str]
