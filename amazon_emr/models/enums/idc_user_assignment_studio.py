from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IdcUserAssignmentStudio(str, Enum):
    """Indicates whether the Studio has REQUIRED or OPTIONAL IAM Identity Center user assignment. If the value is set to
    REQUIRED, users must be explicitly assigned to the Studio application to access the Studio."""

    REQUIRED = "REQUIRED"
    OPTIONAL = "OPTIONAL"

    __str__ = str.__str__


IdcUserAssignmentStudioOrStr: TypeAlias = Annotated[
    IdcUserAssignmentStudio | str, open_enum_validator(IdcUserAssignmentStudio)
]
