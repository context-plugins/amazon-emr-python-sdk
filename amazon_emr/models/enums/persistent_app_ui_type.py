from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PersistentAppUiType(str, Enum):
    """The persistent application user interface type associated with the presigned URL."""

    SHS = "SHS"
    TEZ = "TEZ"
    YTS = "YTS"

    __str__ = str.__str__


PersistentAppUiTypeOrStr: TypeAlias = Annotated[PersistentAppUiType | str, open_enum_validator(PersistentAppUiType)]
