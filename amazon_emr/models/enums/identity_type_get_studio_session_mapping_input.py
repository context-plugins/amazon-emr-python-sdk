from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IdentityTypeGetStudioSessionMappingInput(str, Enum):
    """Specifies whether the identity to fetch is a user or a group."""

    USER = "USER"
    GROUP = "GROUP"

    __str__ = str.__str__


IdentityTypeGetStudioSessionMappingInputOrStr: TypeAlias = Annotated[
    IdentityTypeGetStudioSessionMappingInput | str, open_enum_validator(IdentityTypeGetStudioSessionMappingInput)
]
