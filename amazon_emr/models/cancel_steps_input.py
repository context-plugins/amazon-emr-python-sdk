from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.step_cancellation_option import StepCancellationOptionOrStr


class CancelStepsInput(SdkBaseModel):
    cluster_id: str = Field(alias="ClusterId")
    """The ClusterID for the specified steps that will be canceled. Use RunJobFlow and ListClusters to get
    ClusterIDs."""

    step_ids: list[str] = Field(alias="StepIds")
    """The list of StepIDs to cancel. Use ListSteps to get steps and their states for the specified cluster."""

    step_cancellation_option: Optional[StepCancellationOptionOrStr] = Field(
        default=UNSET, alias="StepCancellationOption"
    )
    """The option to choose to cancel RUNNING steps. By default, the value is SEND_INTERRUPT."""


class CancelStepsInputDict(TypedDict):
    cluster_id: str
    step_ids: list[str]
    step_cancellation_option: NotRequired[StepCancellationOptionOrStr]
