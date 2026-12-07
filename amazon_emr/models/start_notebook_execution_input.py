from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.output_notebook_format import OutputNotebookFormatOrStr
from .execution_engine_config import ExecutionEngineConfig, ExecutionEngineConfigDict
from .notebook_s3_location_from_input import NotebookS3LocationFromInput, NotebookS3LocationFromInputDict
from .output_notebook_s3_location_from_input import (
    OutputNotebookS3LocationFromInput,
    OutputNotebookS3LocationFromInputDict,
)
from .tag_model import TagModel, TagModelDict


class StartNotebookExecutionInput(SdkBaseModel):
    editor_id: Optional[str] = Field(default=UNSET, alias="EditorId")
    """The unique identifier of the Amazon EMR Notebook to use for notebook execution."""

    relative_path: Optional[str] = Field(default=UNSET, alias="RelativePath")
    """The path and file name of the notebook file for this execution, relative to the path specified for the Amazon EMR
    Notebook. For example, if you specify a path of s3://MyBucket/MyNotebooks when you create an Amazon EMR Notebook for
    a notebook with an ID of e-ABCDEFGHIJK1234567890ABCD (the EditorID of this request), and you specify a RelativePath
    of my_notebook_executions/notebook_execution.ipynb, the location of the file for the notebook execution is
    s3://MyBucket/MyNotebooks/e-ABCDEFGHIJK1234567890ABCD/my_notebook_executions/notebook_execution.ipynb."""

    notebook_execution_name: Optional[str] = Field(default=UNSET, alias="NotebookExecutionName")
    """An optional name for the notebook execution."""

    notebook_params: Optional[str] = Field(default=UNSET, alias="NotebookParams")
    """Input parameters in JSON format passed to the Amazon EMR Notebook at runtime for execution."""

    execution_engine: ExecutionEngineConfig = Field(alias="ExecutionEngine")
    service_role: str = Field(alias="ServiceRole")
    """The name or ARN of the IAM role that is used as the service role for Amazon EMR (the Amazon EMR role) for the
    notebook execution."""

    notebook_instance_security_group_id: Optional[str] = Field(default=UNSET, alias="NotebookInstanceSecurityGroupId")
    """The unique identifier of the Amazon EC2 security group to associate with the Amazon EMR Notebook for this
    notebook execution."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """A list of tags associated with a notebook execution. Tags are user-defined key-value pairs that consist of a
    required key string with a maximum of 128 characters and an optional value string with a maximum of 256
    characters."""

    notebook_s3_location: Optional[NotebookS3LocationFromInput] = Field(default=UNSET, alias="NotebookS3Location")
    output_notebook_s3_location: Optional[OutputNotebookS3LocationFromInput] = Field(
        default=UNSET, alias="OutputNotebookS3Location"
    )
    output_notebook_format: Optional[OutputNotebookFormatOrStr] = Field(default=UNSET, alias="OutputNotebookFormat")
    """The output format for the notebook execution."""

    environment_variables: Optional[dict[str, str]] = Field(default=UNSET, alias="EnvironmentVariables")
    """The environment variables associated with the notebook execution."""


class StartNotebookExecutionInputDict(TypedDict):
    editor_id: NotRequired[str]
    relative_path: NotRequired[str]
    notebook_execution_name: NotRequired[str]
    notebook_params: NotRequired[str]
    execution_engine: ExecutionEngineConfigDict
    service_role: str
    notebook_instance_security_group_id: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
    notebook_s3_location: NotRequired[NotebookS3LocationFromInputDict]
    output_notebook_s3_location: NotRequired[OutputNotebookS3LocationFromInputDict]
    output_notebook_format: NotRequired[OutputNotebookFormatOrStr]
    environment_variables: NotRequired[dict[str, str]]
