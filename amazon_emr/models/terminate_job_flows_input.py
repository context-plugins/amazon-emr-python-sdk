from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TerminateJobFlowsInput(SdkBaseModel):
    job_flow_ids: list[str] = Field(alias="JobFlowIds")
    """A list of job flows to be shut down."""


class TerminateJobFlowsInputDict(TypedDict):
    job_flow_ids: list[str]
