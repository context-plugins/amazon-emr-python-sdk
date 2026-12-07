from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PersistentAppUiTypeList(str, Enum):
    SHS = "SHS"
    TEZ = "TEZ"
    YTS = "YTS"

    __str__ = str.__str__


PersistentAppUiTypeListOrStr: TypeAlias = Annotated[
    PersistentAppUiTypeList | str, open_enum_validator(PersistentAppUiTypeList)
]
