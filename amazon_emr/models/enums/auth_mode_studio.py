from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AuthModeStudio(str, Enum):
    """Specifies whether the Amazon EMR Studio authenticates users with IAM or IAM Identity Center."""

    SSO = "SSO"
    IAM = "IAM"

    __str__ = str.__str__


AuthModeStudioOrStr: TypeAlias = Annotated[AuthModeStudio | str, open_enum_validator(AuthModeStudio)]
