from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ActionOnFailureAmazonEmrStepApi(str, Enum):
    """The action to take when the cluster step fails. Possible values are TERMINATE_CLUSTER, CANCEL_AND_WAIT, and
    CONTINUE. TERMINATE_JOB_FLOW is provided for backward compatibility. We recommend using TERMINATE_CLUSTER instead.
    If a cluster's StepConcurrencyLevel is greater than 1, do not use AddJobFlowSteps to submit a step with this
    parameter set to CANCEL_AND_WAIT or TERMINATE_CLUSTER. The step is not submitted and the action fails with a message
    that the ActionOnFailure setting is not valid. If you change a cluster's StepConcurrencyLevel to be greater than 1
    while a step is running, the ActionO"""

    TERMINATE_JOB_FLOW = "TERMINATE_JOB_FLOW"
    TERMINATE_CLUSTER = "TERMINATE_CLUSTER"
    CANCEL_AND_WAIT = "CANCEL_AND_WAIT"
    CONTINUE = "CONTINUE"

    __str__ = str.__str__


ActionOnFailureAmazonEmrStepApiOrStr: TypeAlias = Annotated[
    ActionOnFailureAmazonEmrStepApi | str, open_enum_validator(ActionOnFailureAmazonEmrStepApi)
]
