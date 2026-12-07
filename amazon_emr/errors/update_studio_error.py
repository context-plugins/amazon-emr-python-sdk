from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateStudioErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateStudioError:
    def map(self, status_code: int, content: bytes) -> UpdateStudioErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_studio_error_mapper: Final[ErrorMapper[UpdateStudioErrorBody]] = _UpdateStudioError()
