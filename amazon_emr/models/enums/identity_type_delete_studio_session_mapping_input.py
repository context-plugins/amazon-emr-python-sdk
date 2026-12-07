from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IdentityTypeDeleteStudioSessionMappingInput(str, Enum):
    """Specifies whether the identity to delete from the Amazon EMR Studio is a user or a group."""

    USER = "USER"
    GROUP = "GROUP"

    __str__ = str.__str__


IdentityTypeDeleteStudioSessionMappingInputOrStr: TypeAlias = Annotated[
    IdentityTypeDeleteStudioSessionMappingInput | str, open_enum_validator(IdentityTypeDeleteStudioSessionMappingInput)
]
