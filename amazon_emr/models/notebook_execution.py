from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.output_notebook_format import OutputNotebookFormatOrStr
from .enums.status import StatusOrStr
from .execution_engine_config import ExecutionEngineConfig, ExecutionEngineConfigDict
from .notebook_s3_location_for_output import NotebookS3LocationForOutput, NotebookS3LocationForOutputDict
from .output_notebook_s3_location_for_output import (
    OutputNotebookS3LocationForOutput,
    OutputNotebookS3LocationForOutputDict,
)
from .tag_model import TagModel, TagModelDict


class NotebookExecution(SdkBaseModel):
    notebook_execution_id: Optional[str] = Field(default=UNSET, alias="NotebookExecutionId")
    """The unique identifier of a notebook execution."""

    editor_id: Optional[str] = Field(default=UNSET, alias="EditorId")
    """The unique identifier of the Amazon EMR Notebook that is used for the notebook execution."""

    execution_engine: Optional[ExecutionEngineConfig] = Field(default=UNSET, alias="ExecutionEngine")
    notebook_execution_name: Optional[str] = Field(default=UNSET, alias="NotebookExecutionName")
    """A name for the notebook execution."""

    notebook_params: Optional[str] = Field(default=UNSET, alias="NotebookParams")
    """Input parameters in JSON format passed to the Amazon EMR Notebook at runtime for execution."""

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
    """The timestamp when notebook execution ended."""

    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name (ARN) of the notebook execution."""

    output_notebook_uri: Optional[str] = Field(default=UNSET, alias="OutputNotebookURI")
    """The location of the notebook execution's output file in Amazon S3."""

    last_state_change_reason: Optional[str] = Field(default=UNSET, alias="LastStateChangeReason")
    """The reason for the latest status change of the notebook execution."""

    notebook_instance_security_group_id: Optional[str] = Field(default=UNSET, alias="NotebookInstanceSecurityGroupId")
    """The unique identifier of the Amazon EC2 security group associated with the Amazon EMR Notebook instance. For more
    information see Specifying Amazon EC2 Security Groups for Amazon EMR Notebooks in the Amazon EMR Management
    Guide."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """A list of tags associated with a notebook execution. Tags are user-defined key-value pairs that consist of a
    required key string with a maximum of 128 characters and an optional value string with a maximum of 256
    characters."""

    notebook_s3_location: Optional[NotebookS3LocationForOutput] = Field(default=UNSET, alias="NotebookS3Location")
    output_notebook_s3_location: Optional[OutputNotebookS3LocationForOutput] = Field(
        default=UNSET, alias="OutputNotebookS3Location"
    )
    output_notebook_format: Optional[OutputNotebookFormatOrStr] = Field(default=UNSET, alias="OutputNotebookFormat")
    """The output format for the notebook execution."""

    environment_variables: Optional[dict[str, str]] = Field(default=UNSET, alias="EnvironmentVariables")
    """The environment variables associated with the notebook execution."""


class NotebookExecutionDict(TypedDict):
    notebook_execution_id: NotRequired[str]
    editor_id: NotRequired[str]
    execution_engine: NotRequired[ExecutionEngineConfigDict]
    notebook_execution_name: NotRequired[str]
    notebook_params: NotRequired[str]
    status: NotRequired[StatusOrStr]
    start_time: NotRequired[RFC3339DateTime]
    end_time: NotRequired[RFC3339DateTime]
    arn: NotRequired[str]
    output_notebook_uri: NotRequired[str]
    last_state_change_reason: NotRequired[str]
    notebook_instance_security_group_id: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
    notebook_s3_location: NotRequired[NotebookS3LocationForOutputDict]
    output_notebook_s3_location: NotRequired[OutputNotebookS3LocationForOutputDict]
    output_notebook_format: NotRequired[OutputNotebookFormatOrStr]
    environment_variables: NotRequired[dict[str, str]]
