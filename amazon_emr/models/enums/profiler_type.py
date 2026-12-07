from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ProfilerType(str, Enum):
    """The profiler type for the persistent application user interface."""

    SHS = "SHS"
    TEZUI = "TEZUI"
    YTS = "YTS"

    __str__ = str.__str__


ProfilerTypeOrStr: TypeAlias = Annotated[ProfilerType | str, open_enum_validator(ProfilerType)]
