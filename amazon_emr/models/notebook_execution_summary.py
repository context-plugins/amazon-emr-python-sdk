from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status import StatusOrStr
from .notebook_s3_location_for_output import NotebookS3LocationForOutput, NotebookS3LocationForOutputDict


class NotebookExecutionSummary(SdkBaseModel):
    notebook_execution_id: Optional[str] = Field(default=UNSET, alias="NotebookExecutionId")
    """The unique identifier of the notebook execution."""

    editor_id: Optional[str] = Field(default=UNSET, alias="EditorId")
    """The unique identifier of the editor associated with the notebook execution."""

    notebook_execution_name: Optional[str] = Field(default=UNSET, alias="NotebookExecutionName")
    """The name of the notebook execution."""

    status: Optional[StatusOrStr] = Field(default=UNSET, alias="Status")
    """The status of the notebook execution. START_PENDING indicates that the cluster has received the execution request
    but execution has not begun. STARTING indicates that the execution is starting on the cluster. RUNNING indicates
    that the execution is being processed by the cluster. FINISHING indicates that execution processing is in the final
    stages. FINISHED indicates that the execution has completed without error. FAILING indicates that the execution is
    failing and will not finish successfully. FAILED indicates that the execution failed. STOP_PENDING indicates that
    the cluster has received a S"""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartTime")
    """The timestamp when notebook execution started."""

    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EndTime")
    """The timestamp when notebook execution started."""

    notebook_s3_location: Optional[NotebookS3LocationForOutput] = Field(default=UNSET, alias="NotebookS3Location")
    execution_engine_id: Optional[str] = Field(default=UNSET, alias="ExecutionEngineId")
    """The unique ID of the execution engine for the notebook execution."""


class NotebookExecutionSummaryDict(TypedDict):
    notebook_execution_id: NotRequired[str]
    editor_id: NotRequired[str]
    notebook_execution_name: NotRequired[str]
    status: NotRequired[StatusOrStr]
    start_time: NotRequired[RFC3339DateTime]
    end_time: NotRequired[RFC3339DateTime]
    notebook_s3_location: NotRequired[NotebookS3LocationForOutputDict]
    execution_engine_id: NotRequired[str]
