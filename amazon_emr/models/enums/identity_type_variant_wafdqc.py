from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IdentityTypeVariantWafdqc(str, Enum):
    """Specifies whether the identity mapped to the Amazon EMR Studio is a user or a group."""

    USER = "USER"
    GROUP = "GROUP"

    __str__ = str.__str__


IdentityTypeVariantWafdqcOrStr: TypeAlias = Annotated[
    IdentityTypeVariantWafdqc | str, open_enum_validator(IdentityTypeVariantWafdqc)
]
