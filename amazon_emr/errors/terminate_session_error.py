from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

TerminateSessionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _TerminateSessionError:
    def map(self, status_code: int, content: bytes) -> TerminateSessionErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


terminate_session_error_mapper: Final[ErrorMapper[TerminateSessionErrorBody]] = _TerminateSessionError()
