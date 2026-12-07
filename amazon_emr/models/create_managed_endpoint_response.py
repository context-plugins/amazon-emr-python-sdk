from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateManagedEndpointResponse(SdkBaseModel):
    id: Optional[str] = UNSET
    """The output contains the ID of the managed endpoint."""

    name: Optional[str] = UNSET
    """The output contains the name of the managed endpoint."""

    arn: Optional[str] = UNSET
    """The output contains the ARN of the managed endpoint."""

    virtual_cluster_id: Optional[str] = Field(default=UNSET, alias="virtualClusterId")
    """The output contains the ID of the virtual cluster."""


class CreateManagedEndpointResponseDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
    arn: NotRequired[str]
    virtual_cluster_id: NotRequired[str]
