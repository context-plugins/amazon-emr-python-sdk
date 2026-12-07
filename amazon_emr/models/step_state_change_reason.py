from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.code_amazon_emr_step_api import CodeAmazonEmrStepApiOrStr


class StepStateChangeReason(SdkBaseModel):
    code: Optional[CodeAmazonEmrStepApiOrStr] = Field(default=UNSET, alias="Code")
    """The programmable code for the state change reason. Note: Currently, the service provides no code for the state
    change."""

    message: Optional[str] = Field(default=UNSET, alias="Message")
    """The descriptive message for the state change reason."""


class StepStateChangeReasonDict(TypedDict):
    code: NotRequired[CodeAmazonEmrStepApiOrStr]
    message: NotRequired[str]
