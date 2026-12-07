from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ActionOnFailureStepSummary(str, Enum):
    """The action to take when the cluster step fails. Possible values are TERMINATE_CLUSTER, CANCEL_AND_WAIT, and
    CONTINUE. TERMINATE_JOB_FLOW is available for backward compatibility."""

    TERMINATE_JOB_FLOW = "TERMINATE_JOB_FLOW"
    TERMINATE_CLUSTER = "TERMINATE_CLUSTER"
    CANCEL_AND_WAIT = "CANCEL_AND_WAIT"
    CONTINUE = "CONTINUE"

    __str__ = str.__str__


ActionOnFailureStepSummaryOrStr: TypeAlias = Annotated[
    ActionOnFailureStepSummary | str, open_enum_validator(ActionOnFailureStepSummary)
]
