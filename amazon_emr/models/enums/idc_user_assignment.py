from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IdcUserAssignment(str, Enum):
    """Specifies whether IAM Identity Center user assignment is REQUIRED or OPTIONAL. If the value is set to REQUIRED,
    users must be explicitly assigned to the Studio application to access the Studio."""

    REQUIRED = "REQUIRED"
    OPTIONAL = "OPTIONAL"

    __str__ = str.__str__


IdcUserAssignmentOrStr: TypeAlias = Annotated[IdcUserAssignment | str, open_enum_validator(IdcUserAssignment)]
