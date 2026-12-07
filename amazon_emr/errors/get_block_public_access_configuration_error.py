from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetBlockPublicAccessConfigurationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetBlockPublicAccessConfigurationError:
    def map(self, status_code: int, content: bytes) -> GetBlockPublicAccessConfigurationErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_block_public_access_configuration_error_mapper: Final[
    ErrorMapper[GetBlockPublicAccessConfigurationErrorBody]
] = _GetBlockPublicAccessConfigurationError()
