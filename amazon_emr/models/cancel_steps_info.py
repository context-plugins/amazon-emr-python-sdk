from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_amazon_emr_step_api import StatusAmazonEmrStepApiOrStr


class CancelStepsInfo(SdkBaseModel):
    step_id: Optional[str] = Field(default=UNSET, alias="StepId")
    """The encrypted StepId of a step."""

    status: Optional[StatusAmazonEmrStepApiOrStr] = Field(default=UNSET, alias="Status")
    """The status of a CancelSteps Request. The value may be SUBMITTED or FAILED."""

    reason: Optional[str] = Field(default=UNSET, alias="Reason")
    """The reason for the failure if the CancelSteps request fails."""


class CancelStepsInfoDict(TypedDict):
    step_id: NotRequired[str]
    status: NotRequired[StatusAmazonEmrStepApiOrStr]
    reason: NotRequired[str]
