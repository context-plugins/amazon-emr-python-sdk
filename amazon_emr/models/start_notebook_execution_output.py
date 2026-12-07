from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StartNotebookExecutionOutput(SdkBaseModel):
    notebook_execution_id: Optional[str] = Field(default=UNSET, alias="NotebookExecutionId")
    """The unique identifier of the notebook execution."""


class StartNotebookExecutionOutputDict(TypedDict):
    notebook_execution_id: NotRequired[str]
