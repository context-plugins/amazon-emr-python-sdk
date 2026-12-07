from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ScaleDownBehaviorRunJobFlowInput(str, Enum):
    """Specifies the way that individual Amazon EC2 instances terminate when an automatic scale-in activity occurs or an
    instance group is resized. TERMINATE_AT_INSTANCE_HOUR indicates that Amazon EMR terminates nodes at the
    instance-hour boundary, regardless of when the request to terminate the instance was submitted. This option is only
    available with Amazon EMR 5.1.0 and later and is the default for clusters created using that version.
    TERMINATE_AT_TASK_COMPLETION indicates that Amazon EMR adds nodes to a deny list and drains tasks from nodes before
    terminating the Amazon EC2 instances, regardless"""

    TERMINATE_AT_INSTANCE_HOUR = "TERMINATE_AT_INSTANCE_HOUR"
    TERMINATE_AT_TASK_COMPLETION = "TERMINATE_AT_TASK_COMPLETION"

    __str__ = str.__str__


ScaleDownBehaviorRunJobFlowInputOrStr: TypeAlias = Annotated[
    ScaleDownBehaviorRunJobFlowInput | str, open_enum_validator(ScaleDownBehaviorRunJobFlowInput)
]
