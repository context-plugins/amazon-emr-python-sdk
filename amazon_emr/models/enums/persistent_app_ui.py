from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PersistentAppUi(str, Enum):
    """Monitoring configurations for the persistent application UI."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


PersistentAppUiOrStr: TypeAlias = Annotated[PersistentAppUi | str, open_enum_validator(PersistentAppUi)]
