from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AddJobFlowStepsOutput(SdkBaseModel):
    step_ids: Optional[list[str]] = Field(default=UNSET, alias="StepIds")
    """The identifiers of the list of steps added to the job flow."""


class AddJobFlowStepsOutputDict(TypedDict):
    step_ids: NotRequired[list[str]]
