from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CancelJobRunResponse(SdkBaseModel):
    id: Optional[str] = UNSET
    """The output contains the ID of the cancelled job run."""

    virtual_cluster_id: Optional[str] = Field(default=UNSET, alias="virtualClusterId")
    """The output contains the virtual cluster ID for which the job run is cancelled."""


class CancelJobRunResponseDict(TypedDict):
    id: NotRequired[str]
    virtual_cluster_id: NotRequired[str]
