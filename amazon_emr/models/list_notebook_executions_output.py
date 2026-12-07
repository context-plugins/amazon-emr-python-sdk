from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .notebook_execution_summary import NotebookExecutionSummary, NotebookExecutionSummaryDict


class ListNotebookExecutionsOutput(SdkBaseModel):
    notebook_executions: Optional[list[NotebookExecutionSummary]] = Field(default=UNSET, alias="NotebookExecutions")
    """A list of notebook executions."""

    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """A pagination token that a subsequent ListNotebookExecutions can use to determine the next set of results to
    retrieve."""


class ListNotebookExecutionsOutputDict(TypedDict):
    notebook_executions: NotRequired[list[NotebookExecutionSummaryDict]]
    marker: NotRequired[str]
