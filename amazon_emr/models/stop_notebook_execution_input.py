from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class StopNotebookExecutionInput(SdkBaseModel):
    notebook_execution_id: str = Field(alias="NotebookExecutionId")
    """The unique identifier of the notebook execution."""


class StopNotebookExecutionInputDict(TypedDict):
    notebook_execution_id: str
