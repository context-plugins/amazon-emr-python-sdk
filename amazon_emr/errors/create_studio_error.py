from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateStudioErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateStudioError:
    def map(self, status_code: int, content: bytes) -> CreateStudioErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_studio_error_mapper: Final[ErrorMapper[CreateStudioErrorBody]] = _CreateStudioError()
