from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RepoUpgradeOnBoot(str, Enum):
    """Applies only when CustomAmiID is used. Specifies the type of updates that the Amazon Linux AMI package
    repositories apply when an instance boots using the AMI."""

    SECURITY = "SECURITY"
    NONE = "NONE"

    __str__ = str.__str__


RepoUpgradeOnBootOrStr: TypeAlias = Annotated[RepoUpgradeOnBoot | str, open_enum_validator(RepoUpgradeOnBoot)]
