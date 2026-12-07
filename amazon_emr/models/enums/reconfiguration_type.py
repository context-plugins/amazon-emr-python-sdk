from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ReconfigurationType(str, Enum):
    """Type of reconfiguration requested. Valid values are MERGE and OVERWRITE."""

    OVERWRITE = "OVERWRITE"
    MERGE = "MERGE"

    __str__ = str.__str__


ReconfigurationTypeOrStr: TypeAlias = Annotated[ReconfigurationType | str, open_enum_validator(ReconfigurationType)]
