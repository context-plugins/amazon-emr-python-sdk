from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetSessionEndpoint2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetSessionEndpoint2Error:
    def map(self, status_code: int, content: bytes) -> GetSessionEndpoint2ErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_session_endpoint2_error_mapper: Final[ErrorMapper[GetSessionEndpoint2ErrorBody]] = _GetSessionEndpoint2Error()
