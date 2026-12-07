from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CertificateProviderType(str, Enum):
    """The TLS certificate type. Acceptable values: PEM or Custom."""

    PEM = "PEM"

    __str__ = str.__str__


CertificateProviderTypeOrStr: TypeAlias = Annotated[
    CertificateProviderType | str, open_enum_validator(CertificateProviderType)
]
