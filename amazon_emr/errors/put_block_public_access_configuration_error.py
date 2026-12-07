from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PutBlockPublicAccessConfigurationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PutBlockPublicAccessConfigurationError:
    def map(self, status_code: int, content: bytes) -> PutBlockPublicAccessConfigurationErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


put_block_public_access_configuration_error_mapper: Final[
    ErrorMapper[PutBlockPublicAccessConfigurationErrorBody]
] = _PutBlockPublicAccessConfigurationError()
