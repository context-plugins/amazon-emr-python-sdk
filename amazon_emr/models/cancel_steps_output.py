from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cancel_steps_info import CancelStepsInfo, CancelStepsInfoDict


class CancelStepsOutput(SdkBaseModel):
    cancel_steps_info_list: Optional[list[CancelStepsInfo]] = Field(default=UNSET, alias="CancelStepsInfoList")
    """A list of CancelStepsInfo, which shows the status of specified cancel requests for each StepID specified."""


class CancelStepsOutputDict(TypedDict):
    cancel_steps_info_list: NotRequired[list[CancelStepsInfoDict]]
