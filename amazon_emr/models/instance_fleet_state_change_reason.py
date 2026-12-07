from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.code_amazon_emr_instance_fleet_api import CodeAmazonEmrInstanceFleetApiOrStr


class InstanceFleetStateChangeReason(SdkBaseModel):
    code: Optional[CodeAmazonEmrInstanceFleetApiOrStr] = Field(default=UNSET, alias="Code")
    """A code corresponding to the reason the state change occurred."""

    message: Optional[str] = Field(default=UNSET, alias="Message")
    """An explanatory message."""


class InstanceFleetStateChangeReasonDict(TypedDict):
    code: NotRequired[CodeAmazonEmrInstanceFleetApiOrStr]
    message: NotRequired[str]
