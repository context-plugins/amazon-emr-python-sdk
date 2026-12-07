from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.action_on_failure import ActionOnFailureOrStr
from .hadoop_jar_step_config import HadoopJarStepConfig, HadoopJarStepConfigDict
from .step_monitoring_configuration import StepMonitoringConfiguration, StepMonitoringConfigurationDict


class StepConfig(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the step."""

    action_on_failure: Optional[ActionOnFailureOrStr] = Field(default=UNSET, alias="ActionOnFailure")
    """The action to take when the step fails. Use one of the following values: TERMINATE_CLUSTER - Shuts down the
    cluster. CANCEL_AND_WAIT - Cancels any pending steps and returns the cluster to the WAITING state. CONTINUE -
    Continues to the next step in the queue. TERMINATE_JOB_FLOW - Shuts down the cluster. TERMINATE_JOB_FLOW is provided
    for backward compatibility. We recommend using TERMINATE_CLUSTER instead. If a cluster's StepConcurrencyLevel is
    greater than 1, do not use AddJobFlowSteps to submit a step with this parameter set to CANCEL_AND_WAIT or
    TERMINATE_CLUSTER. The step is not submitted a"""

    hadoop_jar_step: HadoopJarStepConfig = Field(alias="HadoopJarStep")
    step_monitoring_configuration: Optional[StepMonitoringConfiguration] = Field(
        default=UNSET, alias="StepMonitoringConfiguration"
    )


class StepConfigDict(TypedDict):
    name: str
    action_on_failure: NotRequired[ActionOnFailureOrStr]
    hadoop_jar_step: HadoopJarStepConfigDict
    step_monitoring_configuration: NotRequired[StepMonitoringConfigurationDict]
