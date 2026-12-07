from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class InstanceFleetTimeline(SdkBaseModel):
    creation_date_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationDateTime")
    """The time and date the instance fleet was created."""

    ready_date_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ReadyDateTime")
    """The time and date the instance fleet was ready to run jobs."""

    end_date_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EndDateTime")
    """The time and date the instance fleet terminated."""


class InstanceFleetTimelineDict(TypedDict):
    creation_date_time: NotRequired[RFC3339DateTime]
    ready_date_time: NotRequired[RFC3339DateTime]
    end_date_time: NotRequired[RFC3339DateTime]
