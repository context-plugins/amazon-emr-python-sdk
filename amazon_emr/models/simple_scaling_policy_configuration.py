from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.adjustment_type import AdjustmentTypeOrStr


class SimpleScalingPolicyConfiguration(SdkBaseModel):
    adjustment_type: Optional[AdjustmentTypeOrStr] = Field(default=UNSET, alias="AdjustmentType")
    """The way in which Amazon EC2 instances are added (if ScalingAdjustment is a positive number) or terminated (if
    ScalingAdjustment is a negative number) each time the scaling activity is triggered. CHANGE_IN_CAPACITY is the
    default. CHANGE_IN_CAPACITY indicates that the Amazon EC2 instance count increments or decrements by
    ScalingAdjustment, which should be expressed as an integer. PERCENT_CHANGE_IN_CAPACITY indicates the instance count
    increments or decrements by the percentage specified by ScalingAdjustment, which should be expressed as an integer.
    For example, 20 indicates an increase in 20% i"""

    scaling_adjustment: int = Field(alias="ScalingAdjustment")
    """The amount by which to scale in or scale out, based on the specified AdjustmentType. A positive value adds to the
    instance group's Amazon EC2 instance count while a negative number removes instances. If AdjustmentType is set to
    EXACT_CAPACITY, the number should only be a positive integer. If AdjustmentType is set to
    PERCENT_CHANGE_IN_CAPACITY, the value should express the percentage as an integer. For example, -20 indicates a
    decrease in 20% increments of cluster capacity."""

    cool_down: Optional[int] = Field(default=UNSET, alias="CoolDown")
    """The amount of time, in seconds, after a scaling activity completes before any further trigger-related scaling
    activities can start. The default value is 0."""


class SimpleScalingPolicyConfigurationDict(TypedDict):
    adjustment_type: NotRequired[AdjustmentTypeOrStr]
    scaling_adjustment: int
    cool_down: NotRequired[int]
