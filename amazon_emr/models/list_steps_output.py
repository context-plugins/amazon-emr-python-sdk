from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .step_summary import StepSummary, StepSummaryDict


class ListStepsOutput(SdkBaseModel):
    steps: Optional[list[StepSummary]] = Field(default=UNSET, alias="Steps")
    """The filtered list of steps for the cluster."""

    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """The maximum number of steps that a single ListSteps action returns is 50. To return a longer list of steps, use
    multiple ListSteps actions along with the Marker parameter, which is a pagination token that indicates the next set
    of results to retrieve."""


class ListStepsOutputDict(TypedDict):
    steps: NotRequired[list[StepSummaryDict]]
    marker: NotRequired[str]
