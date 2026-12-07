from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bootstrap_action_detail import BootstrapActionDetail, BootstrapActionDetailDict
from .enums.scale_down_behavior import ScaleDownBehaviorOrStr
from .job_flow_execution_status_detail import JobFlowExecutionStatusDetail, JobFlowExecutionStatusDetailDict
from .job_flow_instances_detail import JobFlowInstancesDetail, JobFlowInstancesDetailDict
from .step_detail import StepDetail, StepDetailDict


class JobFlowDetail(SdkBaseModel):
    job_flow_id: str = Field(alias="JobFlowId")
    """The job flow identifier."""

    name: str = Field(alias="Name")
    """The name of the job flow."""

    log_uri: Optional[str] = Field(default=UNSET, alias="LogUri")
    """The location in Amazon S3 where log files for the job are stored."""

    log_encryption_kms_key_id: Optional[str] = Field(default=UNSET, alias="LogEncryptionKmsKeyId")
    """The KMS key used for encrypting log files. This attribute is only available with Amazon EMR 5.30.0 and later,
    excluding 6.0.0."""

    ami_version: Optional[str] = Field(default=UNSET, alias="AmiVersion")
    """Applies only to Amazon EMR AMI versions 3.x and 2.x. For Amazon EMR releases 4.0 and later, ReleaseLabel is used.
    To specify a custom AMI, use CustomAmiID."""

    execution_status_detail: JobFlowExecutionStatusDetail = Field(alias="ExecutionStatusDetail")
    instances: JobFlowInstancesDetail = Field(alias="Instances")
    steps: Optional[list[StepDetail]] = Field(default=UNSET, alias="Steps")
    """A list of steps run by the job flow."""

    bootstrap_actions: Optional[list[BootstrapActionDetail]] = Field(default=UNSET, alias="BootstrapActions")
    """A list of the bootstrap actions run by the job flow."""

    supported_products: Optional[list[str]] = Field(default=UNSET, alias="SupportedProducts")
    """A list of strings set by third-party software when the job flow is launched. If you are not using third-party
    software to manage the job flow, this value is empty."""

    visible_to_all_users: Optional[bool] = Field(default=UNSET, alias="VisibleToAllUsers")
    """Indicates whether the cluster is visible to IAM principals in the Amazon Web Services account associated with the
    cluster. When true, IAM principals in the Amazon Web Services account can perform Amazon EMR cluster actions that
    their IAM policies allow. When false, only the IAM principal that created the cluster and the Amazon Web Services
    account root user can perform Amazon EMR actions, regardless of IAM permissions policies attached to other IAM
    principals. The default value is true if a value is not provided when creating a cluster using the Amazon EMR API
    RunJobFlow command, the CLI creat"""

    job_flow_role: Optional[str] = Field(default=UNSET, alias="JobFlowRole")
    """The IAM role that was specified when the job flow was launched. The Amazon EC2 instances of the job flow assume
    this role."""

    service_role: Optional[str] = Field(default=UNSET, alias="ServiceRole")
    """The IAM role that is assumed by the Amazon EMR service to access Amazon Web Services resources on your behalf."""

    auto_scaling_role: Optional[str] = Field(default=UNSET, alias="AutoScalingRole")
    """An IAM role for automatic scaling policies. The default role is EMR_AutoScaling_DefaultRole. The IAM role
    provides a way for the automatic scaling feature to get the required permissions it needs to launch and terminate
    Amazon EC2 instances in an instance group."""

    scale_down_behavior: Optional[ScaleDownBehaviorOrStr] = Field(default=UNSET, alias="ScaleDownBehavior")
    """The way that individual Amazon EC2 instances terminate when an automatic scale-in activity occurs or an instance
    group is resized. TERMINATE_AT_INSTANCE_HOUR indicates that Amazon EMR terminates nodes at the instance-hour
    boundary, regardless of when the request to terminate the instance was submitted. This option is only available with
    Amazon EMR 5.1.0 and later and is the default for clusters created using that version. TERMINATE_AT_TASK_COMPLETION
    indicates that Amazon EMR adds nodes to a deny list and drains tasks from nodes before terminating the Amazon EC2
    instances, regardless of the in"""


class JobFlowDetailDict(TypedDict):
    job_flow_id: str
    name: str
    log_uri: NotRequired[str]
    log_encryption_kms_key_id: NotRequired[str]
    ami_version: NotRequired[str]
    execution_status_detail: JobFlowExecutionStatusDetailDict
    instances: JobFlowInstancesDetailDict
    steps: NotRequired[list[StepDetailDict]]
    bootstrap_actions: NotRequired[list[BootstrapActionDetailDict]]
    supported_products: NotRequired[list[str]]
    visible_to_all_users: NotRequired[bool]
    job_flow_role: NotRequired[str]
    service_role: NotRequired[str]
    auto_scaling_role: NotRequired[str]
    scale_down_behavior: NotRequired[ScaleDownBehaviorOrStr]
