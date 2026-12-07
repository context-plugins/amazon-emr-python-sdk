from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .scaling_action import ScalingAction, ScalingActionDict
from .scaling_trigger import ScalingTrigger, ScalingTriggerDict


class ScalingRule(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name used to identify an automatic scaling rule. Rule names must be unique within a scaling policy."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A friendly, more verbose description of the automatic scaling rule."""

    action: ScalingAction = Field(alias="Action")
    trigger: ScalingTrigger = Field(alias="Trigger")


class ScalingRuleDict(TypedDict):
    name: str
    description: NotRequired[str]
    action: ScalingActionDict
    trigger: ScalingTriggerDict
