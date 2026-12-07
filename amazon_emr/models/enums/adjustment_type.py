from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AdjustmentType(str, Enum):
    """The way in which Amazon EC2 instances are added (if ScalingAdjustment is a positive number) or terminated (if
    ScalingAdjustment is a negative number) each time the scaling activity is triggered. CHANGE_IN_CAPACITY is the
    default. CHANGE_IN_CAPACITY indicates that the Amazon EC2 instance count increments or decrements by
    ScalingAdjustment, which should be expressed as an integer. PERCENT_CHANGE_IN_CAPACITY indicates the instance count
    increments or decrements by the percentage specified by ScalingAdjustment, which should be expressed as an integer.
    For example, 20 indicates an increase in 20% i"""

    CHANGE_IN_CAPACITY = "CHANGE_IN_CAPACITY"
    PERCENT_CHANGE_IN_CAPACITY = "PERCENT_CHANGE_IN_CAPACITY"
    EXACT_CAPACITY = "EXACT_CAPACITY"

    __str__ = str.__str__


AdjustmentTypeOrStr: TypeAlias = Annotated[AdjustmentType | str, open_enum_validator(AdjustmentType)]
