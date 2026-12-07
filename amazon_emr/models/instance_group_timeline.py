from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class InstanceGroupTimeline(SdkBaseModel):
    creation_date_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationDateTime")
    """The creation date and time of the instance group."""

    ready_date_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ReadyDateTime")
    """The date and time when the instance group became ready to perform tasks."""

    end_date_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EndDateTime")
    """The date and time when the instance group terminated."""


class InstanceGroupTimelineDict(TypedDict):
    creation_date_time: NotRequired[RFC3339DateTime]
    ready_date_time: NotRequired[RFC3339DateTime]
    end_date_time: NotRequired[RFC3339DateTime]
