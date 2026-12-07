from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StepCancellationOption(str, Enum):
    """The option to choose to cancel RUNNING steps. By default, the value is SEND_INTERRUPT."""

    SEND_INTERRUPT = "SEND_INTERRUPT"
    TERMINATE_PROCESS = "TERMINATE_PROCESS"

    __str__ = str.__str__


StepCancellationOptionOrStr: TypeAlias = Annotated[
    StepCancellationOption | str, open_enum_validator(StepCancellationOption)
]
