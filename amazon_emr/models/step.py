from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.action_on_failure_amazon_emr_step_api import ActionOnFailureAmazonEmrStepApiOrStr
from .hadoop_step_config import HadoopStepConfig, HadoopStepConfigDict
from .step_additional_info import StepAdditionalInfo, StepAdditionalInfoDict
from .step_status import StepStatus, StepStatusDict


class Step(SdkBaseModel):
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The identifier of the cluster step."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the cluster step."""

    config: Optional[HadoopStepConfig] = Field(default=UNSET, alias="Config")
    action_on_failure: Optional[ActionOnFailureAmazonEmrStepApiOrStr] = Field(default=UNSET, alias="ActionOnFailure")
    """The action to take when the cluster step fails. Possible values are TERMINATE_CLUSTER, CANCEL_AND_WAIT, and
    CONTINUE. TERMINATE_JOB_FLOW is provided for backward compatibility. We recommend using TERMINATE_CLUSTER instead.
    If a cluster's StepConcurrencyLevel is greater than 1, do not use AddJobFlowSteps to submit a step with this
    parameter set to CANCEL_AND_WAIT or TERMINATE_CLUSTER. The step is not submitted and the action fails with a message
    that the ActionOnFailure setting is not valid. If you change a cluster's StepConcurrencyLevel to be greater than 1
    while a step is running, the ActionO"""

    status: Optional[StepStatus] = Field(default=UNSET, alias="Status")
    execution_role_arn: Optional[str] = Field(default=UNSET, alias="ExecutionRoleArn")
    """The Amazon Resource Name (ARN) of the runtime role for a step on the cluster. The runtime role can be a
    cross-account IAM role. The runtime role ARN is a combination of account ID, role name, and role type using the
    following format: arn:partition:service:region:account:resource. For example, arn:aws:IAM::1234567890:role/ReadOnly
    is a correctly formatted runtime role ARN."""

    log_uri: Optional[str] = Field(default=UNSET, alias="LogUri")
    """The Amazon S3 destination URI for log publishing."""

    encryption_key_arn: Optional[str] = Field(default=UNSET, alias="EncryptionKeyArn")
    """The KMS key ARN to encrypt the logs published to the given Amazon S3 destination."""

    additional_info: Optional[StepAdditionalInfo] = Field(default=UNSET, alias="AdditionalInfo")


class StepDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
    config: NotRequired[HadoopStepConfigDict]
    action_on_failure: NotRequired[ActionOnFailureAmazonEmrStepApiOrStr]
    status: NotRequired[StepStatusDict]
    execution_role_arn: NotRequired[str]
    log_uri: NotRequired[str]
    encryption_key_arn: NotRequired[str]
    additional_info: NotRequired[StepAdditionalInfoDict]
