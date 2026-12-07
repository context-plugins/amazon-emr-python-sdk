from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .step import Step, StepDict


class DescribeStepOutput(SdkBaseModel):
    step: Optional[Step] = Field(default=UNSET, alias="Step")


class DescribeStepOutputDict(TypedDict):
    step: NotRequired[StepDict]
