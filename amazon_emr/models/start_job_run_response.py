from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StartJobRunResponse(SdkBaseModel):
    id: Optional[str] = UNSET
    """This output displays the started job run ID."""

    name: Optional[str] = UNSET
    """This output displays the name of the started job run."""

    arn: Optional[str] = UNSET
    """This output lists the ARN of job run."""

    virtual_cluster_id: Optional[str] = Field(default=UNSET, alias="virtualClusterId")
    """This output displays the virtual cluster ID for which the job run was submitted."""


class StartJobRunResponseDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
    arn: NotRequired[str]
    virtual_cluster_id: NotRequired[str]
