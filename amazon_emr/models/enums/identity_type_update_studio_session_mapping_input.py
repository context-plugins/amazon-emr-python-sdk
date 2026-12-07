from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IdentityTypeUpdateStudioSessionMappingInput(str, Enum):
    """Specifies whether the identity to update is a user or a group."""

    USER = "USER"
    GROUP = "GROUP"

    __str__ = str.__str__


IdentityTypeUpdateStudioSessionMappingInputOrStr: TypeAlias = Annotated[
    IdentityTypeUpdateStudioSessionMappingInput | str, open_enum_validator(IdentityTypeUpdateStudioSessionMappingInput)
]
