from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetSessionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetSessionError:
    def map(self, status_code: int, content: bytes) -> GetSessionErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_session_error_mapper: Final[ErrorMapper[GetSessionErrorBody]] = _GetSessionError()
