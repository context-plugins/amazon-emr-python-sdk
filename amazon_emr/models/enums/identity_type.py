from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IdentityType(str, Enum):
    """Specifies whether the identity to map to the Amazon EMR Studio is a user or a group."""

    USER = "USER"
    GROUP = "GROUP"

    __str__ = str.__str__


IdentityTypeOrStr: TypeAlias = Annotated[IdentityType | str, open_enum_validator(IdentityType)]
