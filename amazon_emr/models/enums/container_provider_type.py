from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ContainerProviderType(str, Enum):
    EKS = "EKS"

    __str__ = str.__str__


ContainerProviderTypeOrStr: TypeAlias = Annotated[
    ContainerProviderType | str, open_enum_validator(ContainerProviderType)
]
