from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ModifyClusterOutput(SdkBaseModel):
    step_concurrency_level: Optional[int] = Field(default=UNSET, alias="StepConcurrencyLevel")
    """The number of steps that can be executed concurrently."""

    extended_support: Optional[bool] = Field(default=UNSET, alias="ExtendedSupport")
    """Reserved."""


class ModifyClusterOutputDict(TypedDict):
    step_concurrency_level: NotRequired[int]
    extended_support: NotRequired[bool]
