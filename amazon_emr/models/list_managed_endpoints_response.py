from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .endpoint import Endpoint, EndpointDict


class ListManagedEndpointsResponse(SdkBaseModel):
    endpoints: Optional[list[Endpoint]] = UNSET
    """The managed endpoints to be listed."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token for the next set of endpoints to return."""


class ListManagedEndpointsResponseDict(TypedDict):
    endpoints: NotRequired[list[EndpointDict]]
    next_token: NotRequired[str]
