from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class InstanceTimeline(SdkBaseModel):
    creation_date_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationDateTime")
    """The creation date and time of the instance."""

    ready_date_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ReadyDateTime")
    """The date and time when the instance was ready to perform tasks."""

    end_date_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EndDateTime")
    """The date and time when the instance was terminated."""


class InstanceTimelineDict(TypedDict):
    creation_date_time: NotRequired[RFC3339DateTime]
    ready_date_time: NotRequired[RFC3339DateTime]
    end_date_time: NotRequired[RFC3339DateTime]
