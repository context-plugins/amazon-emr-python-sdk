from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AuthMode(str, Enum):
    """Specifies whether the Studio authenticates users using IAM or IAM Identity Center."""

    SSO = "SSO"
    IAM = "IAM"

    __str__ = str.__str__


AuthModeOrStr: TypeAlias = Annotated[AuthMode | str, open_enum_validator(AuthMode)]
