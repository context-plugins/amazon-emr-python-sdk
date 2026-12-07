from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .notebook_execution import NotebookExecution, NotebookExecutionDict


class DescribeNotebookExecutionOutput(SdkBaseModel):
    notebook_execution: Optional[NotebookExecution] = Field(default=UNSET, alias="NotebookExecution")


class DescribeNotebookExecutionOutputDict(TypedDict):
    notebook_execution: NotRequired[NotebookExecutionDict]
