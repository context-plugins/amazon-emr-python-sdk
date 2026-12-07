from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateSecurityConfigurationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateSecurityConfigurationError:
    def map(self, status_code: int, content: bytes) -> CreateSecurityConfigurationErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_security_configuration_error_mapper: Final[
    ErrorMapper[CreateSecurityConfigurationErrorBody]
] = _CreateSecurityConfigurationError()
