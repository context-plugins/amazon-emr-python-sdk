from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeStepInput(SdkBaseModel):
    cluster_id: str = Field(alias="ClusterId")
    """The identifier of the cluster with steps to describe."""

    step_id: str = Field(alias="StepId")
    """The identifier of the step to describe."""


class DescribeStepInputDict(TypedDict):
    cluster_id: str
    step_id: str
