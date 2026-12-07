from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListStepsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListStepsError:
    def map(self, status_code: int, content: bytes) -> ListStepsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_steps_error_mapper: Final[ErrorMapper[ListStepsErrorBody]] = _ListStepsError()
