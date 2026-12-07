from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AllowAwsToRetainLogs(str, Enum):
    """Determines whether Amazon Web Services can retain logs."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


AllowAwsToRetainLogsOrStr: TypeAlias = Annotated[AllowAwsToRetainLogs | str, open_enum_validator(AllowAwsToRetainLogs)]
