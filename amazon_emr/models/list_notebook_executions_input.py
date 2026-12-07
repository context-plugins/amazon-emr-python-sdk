from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_list_notebook_executions_input import StatusListNotebookExecutionsInputOrStr


class ListNotebookExecutionsInput(SdkBaseModel):
    editor_id: Optional[str] = Field(default=UNSET, alias="EditorId")
    """The unique ID of the editor associated with the notebook execution."""

    status: Optional[StatusListNotebookExecutionsInputOrStr] = Field(default=UNSET, alias="Status")
    """The status filter for listing notebook executions. START_PENDING indicates that the cluster has received the
    execution request but execution has not begun. STARTING indicates that the execution is starting on the cluster.
    RUNNING indicates that the execution is being processed by the cluster. FINISHING indicates that execution
    processing is in the final stages. FINISHED indicates that the execution has completed without error. FAILING
    indicates that the execution is failing and will not finish successfully. FAILED indicates that the execution
    failed. STOP_PENDING indicates that the cluster has"""

    from_: Optional[RFC3339DateTime] = Field(default=UNSET, alias="From")
    """The beginning of time range filter for listing notebook executions. The default is the timestamp of 30 days
    ago."""

    to: Optional[RFC3339DateTime] = Field(default=UNSET, alias="To")
    """The end of time range filter for listing notebook executions. The default is the current timestamp."""

    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """The pagination token, returned by a previous ListNotebookExecutions call, that indicates the start of the list
    for this ListNotebookExecutions call."""

    execution_engine_id: Optional[str] = Field(default=UNSET, alias="ExecutionEngineId")
    """The unique ID of the execution engine."""


class ListNotebookExecutionsInputDict(TypedDict):
    editor_id: NotRequired[str]
    status: NotRequired[StatusListNotebookExecutionsInputOrStr]
    from_: NotRequired[RFC3339DateTime]
    to: NotRequired[RFC3339DateTime]
    marker: NotRequired[str]
    execution_engine_id: NotRequired[str]
