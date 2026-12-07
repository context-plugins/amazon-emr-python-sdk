from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.step_state import StepStateOrStr


class ListStepsInput(SdkBaseModel):
    cluster_id: str = Field(alias="ClusterId")
    """The identifier of the cluster for which to list the steps."""

    step_states: Optional[list[StepStateOrStr]] = Field(default=UNSET, alias="StepStates")
    """The filter to limit the step list based on certain states."""

    step_ids: Optional[list[str]] = Field(default=UNSET, alias="StepIds")
    """The filter to limit the step list based on the identifier of the steps. You can specify a maximum of ten Step
    IDs. The character constraint applies to the overall length of the array."""

    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """The maximum number of steps that a single ListSteps action returns is 50. To return a longer list of steps, use
    multiple ListSteps actions along with the Marker parameter, which is a pagination token that indicates the next set
    of results to retrieve."""


class ListStepsInputDict(TypedDict):
    cluster_id: str
    step_states: NotRequired[list[StepStateOrStr]]
    step_ids: NotRequired[list[str]]
    marker: NotRequired[str]
