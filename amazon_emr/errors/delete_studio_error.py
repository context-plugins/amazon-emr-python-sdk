from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteStudioErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteStudioError:
    def map(self, status_code: int, content: bytes) -> DeleteStudioErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_studio_error_mapper: Final[ErrorMapper[DeleteStudioErrorBody]] = _DeleteStudioError()
