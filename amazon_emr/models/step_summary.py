from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.action_on_failure_step_summary import ActionOnFailureStepSummaryOrStr
from .hadoop_step_config import HadoopStepConfig, HadoopStepConfigDict
from .step_additional_info import StepAdditionalInfo, StepAdditionalInfoDict
from .step_status import StepStatus, StepStatusDict


class StepSummary(SdkBaseModel):
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The identifier of the cluster step."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the cluster step."""

    config: Optional[HadoopStepConfig] = Field(default=UNSET, alias="Config")
    action_on_failure: Optional[ActionOnFailureStepSummaryOrStr] = Field(default=UNSET, alias="ActionOnFailure")
    """The action to take when the cluster step fails. Possible values are TERMINATE_CLUSTER, CANCEL_AND_WAIT, and
    CONTINUE. TERMINATE_JOB_FLOW is available for backward compatibility."""

    status: Optional[StepStatus] = Field(default=UNSET, alias="Status")
    log_uri: Optional[str] = Field(default=UNSET, alias="LogUri")
    """The Amazon S3 destination URI for log publishing."""

    encryption_key_arn: Optional[str] = Field(default=UNSET, alias="EncryptionKeyArn")
    """The KMS key ARN to encrypt the logs published to the given Amazon S3 destination."""

    additional_info: Optional[StepAdditionalInfo] = Field(default=UNSET, alias="AdditionalInfo")


class StepSummaryDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
    config: NotRequired[HadoopStepConfigDict]
    action_on_failure: NotRequired[ActionOnFailureStepSummaryOrStr]
    status: NotRequired[StepStatusDict]
    log_uri: NotRequired[str]
    encryption_key_arn: NotRequired[str]
    additional_info: NotRequired[StepAdditionalInfoDict]
