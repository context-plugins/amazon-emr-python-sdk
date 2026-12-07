from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CancelStepsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CancelStepsError:
    def map(self, status_code: int, content: bytes) -> CancelStepsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


cancel_steps_error_mapper: Final[ErrorMapper[CancelStepsErrorBody]] = _CancelStepsError()
