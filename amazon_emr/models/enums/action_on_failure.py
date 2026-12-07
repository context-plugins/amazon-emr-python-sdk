from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ActionOnFailure(str, Enum):
    """The action to take when the step fails. Use one of the following values: TERMINATE_CLUSTER - Shuts down the
    cluster. CANCEL_AND_WAIT - Cancels any pending steps and returns the cluster to the WAITING state. CONTINUE -
    Continues to the next step in the queue. TERMINATE_JOB_FLOW - Shuts down the cluster. TERMINATE_JOB_FLOW is provided
    for backward compatibility. We recommend using TERMINATE_CLUSTER instead. If a cluster's StepConcurrencyLevel is
    greater than 1, do not use AddJobFlowSteps to submit a step with this parameter set to CANCEL_AND_WAIT or
    TERMINATE_CLUSTER. The step is not submitted a"""

    TERMINATE_JOB_FLOW = "TERMINATE_JOB_FLOW"
    TERMINATE_CLUSTER = "TERMINATE_CLUSTER"
    CANCEL_AND_WAIT = "CANCEL_AND_WAIT"
    CONTINUE = "CONTINUE"

    __str__ = str.__str__


ActionOnFailureOrStr: TypeAlias = Annotated[ActionOnFailure | str, open_enum_validator(ActionOnFailure)]
