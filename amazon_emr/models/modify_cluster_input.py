from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ModifyClusterInput(SdkBaseModel):
    cluster_id: str = Field(alias="ClusterId")
    """The unique identifier of the cluster."""

    step_concurrency_level: Optional[int] = Field(default=UNSET, alias="StepConcurrencyLevel")
    """The number of steps that can be executed concurrently. You can specify a minimum of 1 step and a maximum of 256
    steps. We recommend that you do not change this parameter while steps are running or the ActionOnFailure setting may
    not behave as expected. For more information see Step$ActionOnFailure."""

    extended_support: Optional[bool] = Field(default=UNSET, alias="ExtendedSupport")
    """Reserved."""


class ModifyClusterInputDict(TypedDict):
    cluster_id: str
    step_concurrency_level: NotRequired[int]
    extended_support: NotRequired[bool]
