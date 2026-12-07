from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Status(str, Enum):
    """The status of the notebook execution. START_PENDING indicates that the cluster has received the execution request
    but execution has not begun. STARTING indicates that the execution is starting on the cluster. RUNNING indicates
    that the execution is being processed by the cluster. FINISHING indicates that execution processing is in the final
    stages. FINISHED indicates that the execution has completed without error. FAILING indicates that the execution is
    failing and will not finish successfully. FAILED indicates that the execution failed. STOP_PENDING indicates that
    the cluster has received a S"""

    START_PENDING = "START_PENDING"
    STARTING = "STARTING"
    RUNNING = "RUNNING"
    FINISHING = "FINISHING"
    FINISHED = "FINISHED"
    FAILING = "FAILING"
    FAILED = "FAILED"
    STOP_PENDING = "STOP_PENDING"
    STOPPING = "STOPPING"
    STOPPED = "STOPPED"

    __str__ = str.__str__


StatusOrStr: TypeAlias = Annotated[Status | str, open_enum_validator(Status)]
