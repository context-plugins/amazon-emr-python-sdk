from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .step_config import StepConfig, StepConfigDict
from .step_execution_status_detail import StepExecutionStatusDetail, StepExecutionStatusDetailDict


class StepDetail(SdkBaseModel):
    step_config: StepConfig = Field(alias="StepConfig")
    execution_status_detail: StepExecutionStatusDetail = Field(alias="ExecutionStatusDetail")


class StepDetailDict(TypedDict):
    step_config: StepConfigDict
    execution_status_detail: StepExecutionStatusDetailDict
