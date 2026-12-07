from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IdentityTypeListStudioSessionMappingsInput(str, Enum):
    """Specifies whether to return session mappings for users or groups. If not specified, the results include session
    mapping details for both users and groups."""

    USER = "USER"
    GROUP = "GROUP"

    __str__ = str.__str__


IdentityTypeListStudioSessionMappingsInputOrStr: TypeAlias = Annotated[
    IdentityTypeListStudioSessionMappingsInput | str, open_enum_validator(IdentityTypeListStudioSessionMappingsInput)
]
