from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RepoUpgradeOnBootRunJobFlowInput(str, Enum):
    """Applies only when CustomAmiID is used. Specifies which updates from the Amazon Linux AMI package repositories to
    apply automatically when the instance boots using the AMI. If omitted, the default is SECURITY, which indicates that
    only security updates are applied. If NONE is specified, no updates are applied, and all updates must be applied
    manually."""

    SECURITY = "SECURITY"
    NONE = "NONE"

    __str__ = str.__str__


RepoUpgradeOnBootRunJobFlowInputOrStr: TypeAlias = Annotated[
    RepoUpgradeOnBootRunJobFlowInput | str, open_enum_validator(RepoUpgradeOnBootRunJobFlowInput)
]
