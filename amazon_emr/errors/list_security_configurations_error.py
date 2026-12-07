from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListSecurityConfigurationsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListSecurityConfigurationsError:
    def map(self, status_code: int, content: bytes) -> ListSecurityConfigurationsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_security_configurations_error_mapper: Final[
    ErrorMapper[ListSecurityConfigurationsErrorBody]
] = _ListSecurityConfigurationsError()
