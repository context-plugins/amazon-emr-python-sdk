from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_amazon_emr_notebook_execution_api import TypeAmazonEmrNotebookExecutionApiOrStr


class ExecutionEngineConfig(SdkBaseModel):
    id: str = Field(alias="Id")
    """The unique identifier of the execution engine. For an Amazon EMR cluster, this is the cluster ID."""

    type_: Optional[TypeAmazonEmrNotebookExecutionApiOrStr] = Field(default=UNSET, alias="Type")
    """The type of execution engine. A value of EMR specifies an Amazon EMR cluster."""

    master_instance_security_group_id: Optional[str] = Field(default=UNSET, alias="MasterInstanceSecurityGroupId")
    """An optional unique ID of an Amazon EC2 security group to associate with the master instance of the Amazon EMR
    cluster for this notebook execution. For more information see Specifying Amazon EC2 Security Groups for Amazon EMR
    Notebooks in the EMR Management Guide."""

    execution_role_arn: Optional[str] = Field(default=UNSET, alias="ExecutionRoleArn")
    """The execution role ARN required for the notebook execution."""


class ExecutionEngineConfigDict(TypedDict):
    id: str
    type_: NotRequired[TypeAmazonEmrNotebookExecutionApiOrStr]
    master_instance_security_group_id: NotRequired[str]
    execution_role_arn: NotRequired[str]
