from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ScalingConstraints(SdkBaseModel):
    min_capacity: int = Field(alias="MinCapacity")
    """The lower boundary of Amazon EC2 instances in an instance group below which scaling activities are not allowed to
    shrink. Scale-in activities will not terminate instances below this boundary."""

    max_capacity: int = Field(alias="MaxCapacity")
    """The upper boundary of Amazon EC2 instances in an instance group beyond which scaling activities are not allowed
    to grow. Scale-out activities will not add instances beyond this boundary."""


class ScalingConstraintsDict(TypedDict):
    min_capacity: int
    max_capacity: int
