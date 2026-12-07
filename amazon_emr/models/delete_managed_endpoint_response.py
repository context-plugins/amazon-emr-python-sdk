from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteManagedEndpointResponse(SdkBaseModel):
    id: Optional[str] = UNSET
    """The output displays the ID of the managed endpoint."""

    virtual_cluster_id: Optional[str] = Field(default=UNSET, alias="virtualClusterId")
    """The output displays the ID of the endpoint's virtual cluster."""


class DeleteManagedEndpointResponseDict(TypedDict):
    id: NotRequired[str]
    virtual_cluster_id: NotRequired[str]
