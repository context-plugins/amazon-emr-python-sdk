from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

RunJobFlow2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _RunJobFlow2Error:
    def map(self, status_code: int, content: bytes) -> RunJobFlow2ErrorBody:
        match status_code:
            case 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


run_job_flow2_error_mapper: Final[ErrorMapper[RunJobFlow2ErrorBody]] = _RunJobFlow2Error()
